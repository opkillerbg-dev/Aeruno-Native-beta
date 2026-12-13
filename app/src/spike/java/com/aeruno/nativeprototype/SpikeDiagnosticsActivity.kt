package com.aeruno.nativeprototype

import android.Manifest
import android.content.pm.PackageManager
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.location.Location
import android.location.LocationListener
import android.location.LocationManager
import android.os.Build
import android.os.Bundle
import android.os.Looper
import android.os.ext.SdkExtensions
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.health.connect.client.HealthConnectClient
import androidx.health.connect.client.PermissionController
import androidx.health.connect.client.request.AggregateRequest
import androidx.health.connect.client.permission.HealthPermission
import androidx.health.connect.client.records.StepsRecord
import androidx.health.connect.client.time.TimeRangeFilter
import com.aeruno.nativeprototype.ui.theme.AerunoTheme
import java.text.SimpleDateFormat
import java.time.Instant
import java.time.LocalDate
import java.time.ZoneId
import java.util.Date
import java.util.Locale
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.launch

private const val SPIKE_MARKER = "AERUNO_P0_5_SPIKE_DIAGNOSTICS_ONLY"
private const val HEALTH_CONNECT_PACKAGE = "com.google.android.apps.healthdata"

/** P0.5-only diagnostic screen. Reads are on demand; sensor/GPS listeners stop when the Activity pauses. */
class SpikeDiagnosticsActivity : ComponentActivity(), SensorEventListener, LocationListener {
    private val activityScope = CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)
    private val readStepsPermission = HealthPermission.getReadPermission(StepsRecord::class)

    private val healthPermissionLauncher = registerForActivityResult(
        PermissionController.createRequestPermissionResultContract()
    ) { granted ->
        healthSummary.value = if (readStepsPermission in granted) {
            "READ_STEPS granted. Run the aggregate read when ready."
        } else {
            "READ_STEPS not granted. No health data was read."
        }
        if (readStepsPermission in granted) readStepsAggregate()
    }

    private val activityRecognitionLauncher = registerForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { granted ->
        if (granted) startStepCounter() else sensorSummary.value = "ACTIVITY_RECOGNITION not granted. Sensor is off."
    }

    private val locationPermissionLauncher = registerForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { grants ->
        if (grants[Manifest.permission.ACCESS_FINE_LOCATION] == true) {
            startGpsUpdates()
        } else {
            gpsSummary.value = "Precise location was not granted. GPS harness is off."
        }
    }

    private var healthClient: HealthConnectClient? = null
    private lateinit var sensorManager: SensorManager
    private var sensorBaseline: Float? = null
    private var sensorActive = false
    private var gpsActive = false
    private var locationManager: LocationManager? = null

    private val healthAvailability = mutableStateOf("Checking Health Connect availability…")
    private val healthSummary = mutableStateOf("No Health Connect read has been run.")
    private val sensorSummary = mutableStateOf("Stopped. Nothing is being sampled.")
    private val gpsSummary = mutableStateOf("Stopped. No location is being requested or saved.")

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        sensorManager = getSystemService(SENSOR_SERVICE) as SensorManager
        refreshHealthConnectAvailability()
        setContent {
            AerunoTheme {
                SpikeDiagnosticsScreen(
                    healthAvailability = healthAvailability.value,
                    healthSummary = healthSummary.value,
                    sensorSummary = sensorSummary.value,
                    gpsSummary = gpsSummary.value,
                    onRequestReadPermission = ::requestReadPermission,
                    onReadSteps = ::readStepsAggregate,
                    onStartSensor = ::requestSensorPermissionAndStart,
                    onStopSensor = ::stopSensor,
                    onStartGps = ::requestLocationPermissionAndStart,
                    onStopGps = ::stopGps,
                )
            }
        }
    }

    private fun refreshHealthConnectAvailability() {
        val status = runCatching { HealthConnectClient.getSdkStatus(this) }.getOrElse {
            healthAvailability.value = "Health Connect status check failed: ${it.message}"
            return
        }
        val extension = runCatching { SdkExtensions.getExtensionVersion(34) }.getOrDefault(0)
        val providerVersion = runCatching {
            @Suppress("DEPRECATION")
            packageManager.getPackageInfo(HEALTH_CONNECT_PACKAGE, 0).versionName
        }.getOrNull() ?: "not separately reported"
        healthAvailability.value = "Android SDK ${Build.VERSION.SDK_INT}; API 34 extension $extension; Health Connect status $status; provider version $providerVersion"
        healthClient = if (status == HealthConnectClient.SDK_AVAILABLE) {
            runCatching { HealthConnectClient.getOrCreate(this) }.getOrElse {
                healthSummary.value = "Could not create the Health Connect client: ${it.message}"
                null
            }
        } else null
    }

    private fun requestReadPermission() {
        if (healthClient == null) {
            refreshHealthConnectAvailability()
            if (healthClient == null) {
                healthSummary.value = "Health Connect is unavailable or needs an update. No permission request was sent."
                return
            }
        }
        healthPermissionLauncher.launch(setOf(readStepsPermission))
    }

    private fun readStepsAggregate() {
        val client = healthClient
        if (client == null) {
            healthSummary.value = "Health Connect is unavailable."
            return
        }
        activityScope.launch {
            try {
                val granted = client.permissionController.getGrantedPermissions()
                if (readStepsPermission !in granted) {
                    healthSummary.value = "READ_STEPS is not granted. Tap the permission button first."
                    return@launch
                }
                val zone = ZoneId.systemDefault()
                val end = Instant.now()
                val start = LocalDate.now(zone).atStartOfDay(zone).toInstant()
                val response = client.aggregate(
                    AggregateRequest(
                        metrics = setOf(StepsRecord.COUNT_TOTAL),
                        timeRangeFilter = TimeRangeFilter.between(start, end),
                    )
                )
                val count = response[StepsRecord.COUNT_TOTAL]
                healthSummary.value = count?.let { "Today's Health Connect aggregate: $it steps." }
                    ?: "No data returned for today (null aggregate). This is not treated as zero."
            } catch (e: SecurityException) {
                healthSummary.value = "Health Connect permission was unavailable or revoked: ${e.message}"
            } catch (e: Exception) {
                healthSummary.value = "Health Connect aggregate read failed: ${e.message ?: e.javaClass.simpleName}"
            }
        }
    }

    private fun requestSensorPermissionAndStart() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q &&
            checkSelfPermission(Manifest.permission.ACTIVITY_RECOGNITION) != PackageManager.PERMISSION_GRANTED
        ) {
            activityRecognitionLauncher.launch(Manifest.permission.ACTIVITY_RECOGNITION)
        } else {
            startStepCounter()
        }
    }

    private fun startStepCounter() {
        val sensor = sensorManager.getDefaultSensor(Sensor.TYPE_STEP_COUNTER)
        if (sensor == null) {
            sensorSummary.value = "This phone does not expose TYPE_STEP_COUNTER."
            return
        }
        sensorBaseline = null
        sensorActive = sensorManager.registerListener(this, sensor, SensorManager.SENSOR_DELAY_NORMAL)
        sensorSummary.value = if (sensorActive) {
            "Listening while this screen is visible. Values are diagnostic only and are never stored."
        } else {
            "Could not register the step-counter listener."
        }
    }

    private fun stopSensor() {
        if (::sensorManager.isInitialized) sensorManager.unregisterListener(this)
        sensorActive = false
        sensorBaseline = null
        sensorSummary.value = "Stopped. No sensor values were stored."
    }

    override fun onSensorChanged(event: SensorEvent?) {
        if (!sensorActive || event?.sensor?.type != Sensor.TYPE_STEP_COUNTER || event.values.isEmpty()) return
        val raw = event.values[0]
        val baseline = sensorBaseline ?: raw.also { sensorBaseline = it }
        val delta = (raw - baseline).coerceAtLeast(0f)
        sensorSummary.value = String.format(
            Locale.getDefault(),
            "Live raw counter: %.0f; change since listener started: %.0f. Diagnostic only; not written to step history.",
            raw,
            delta,
        )
    }

    override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) = Unit

    private fun requestLocationPermissionAndStart() {
        if (checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED) {
            locationPermissionLauncher.launch(
                arrayOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION)
            )
        } else {
            startGpsUpdates()
        }
    }

    @Suppress("MissingPermission")
    private fun startGpsUpdates() {
        try {
            val manager = getSystemService(LOCATION_SERVICE) as LocationManager
            locationManager = manager
            if (!manager.isProviderEnabled(LocationManager.GPS_PROVIDER)) {
                gpsSummary.value = "GPS provider is disabled. Turn it on before starting this foreground-only harness."
                return
            }
            manager.requestLocationUpdates(LocationManager.GPS_PROVIDER, 1000L, 0f, this, Looper.getMainLooper())
            gpsActive = true
            gpsSummary.value = "Waiting for a GPS fix. This harness runs only while visible and does not save routes or coordinates."
            manager.getLastKnownLocation(LocationManager.GPS_PROVIDER)?.let { location -> onLocationChanged(location) }
        } catch (e: SecurityException) {
            gpsSummary.value = "Location permission was not available: ${e.message}"
        } catch (e: Exception) {
            gpsSummary.value = "GPS harness could not start: ${e.message ?: e.javaClass.simpleName}"
        }
    }

    private fun stopGps() {
        runCatching { locationManager?.removeUpdates(this) }
        locationManager = null
        gpsActive = false
        gpsSummary.value = "Stopped. No location or route was saved."
    }

    override fun onLocationChanged(location: Location) {
        if (!gpsActive) return
        val time = SimpleDateFormat("HH:mm:ss", Locale.getDefault()).format(Date(location.time))
        gpsSummary.value = String.format(
            Locale.getDefault(),
            "GPS fix at %s; accuracy %.1f m; latitude %.5f; longitude %.5f. Display only; not stored.",
            time,
            location.accuracy,
            location.latitude,
            location.longitude,
        )
    }

    override fun onPause() {
        stopSensor()
        stopGps()
        super.onPause()
    }

    override fun onDestroy() {
        activityScope.cancel()
        super.onDestroy()
    }
}

@Composable
private fun SpikeDiagnosticsScreen(
    healthAvailability: String,
    healthSummary: String,
    sensorSummary: String,
    gpsSummary: String,
    onRequestReadPermission: () -> Unit,
    onReadSteps: () -> Unit,
    onStartSensor: () -> Unit,
    onStopSensor: () -> Unit,
    onStartGps: () -> Unit,
    onStopGps: () -> Unit,
) {
    Column(
        modifier = Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(20.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp),
    ) {
        Text("AERUNO · M0 SPIKE LAB", style = MaterialTheme.typography.labelLarge)
        Text("Device diagnostics", style = MaterialTheme.typography.headlineMedium)
        Text("Test-only build. Nothing here is saved to AERUNO history, sent to a server, or read in the background. Revoke READ_STEPS in Settings > Health Connect > App permissions.")
        Text(SPIKE_MARKER, style = MaterialTheme.typography.labelSmall)

        Card(modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("Health Connect · D01", style = MaterialTheme.typography.titleLarge)
                Text(healthAvailability)
                Text(healthSummary)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(onClick = onRequestReadPermission) { Text("Request READ_STEPS") }
                    Button(onClick = onReadSteps) { Text("Read today's aggregate") }
                }
            }
        }

        Card(modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("Sensor shadow · diagnostic only", style = MaterialTheme.typography.titleLarge)
                Text("The raw TYPE_STEP_COUNTER is shown only while this screen is visible. It is never written to step history.")
                Text(sensorSummary)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(onClick = onStartSensor) { Text("Start shadow") }
                    Button(onClick = onStopSensor) { Text("Stop") }
                }
            }
        }

        Card(modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("GPS harness · S3", style = MaterialTheme.typography.titleLarge)
                Text("Requests GPS only after a tap. Updates stop when the app leaves the foreground. No route file is created.")
                Text(gpsSummary)
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Button(onClick = onStartGps) { Text("Start GPS") }
                    Button(onClick = onStopGps) { Text("Stop") }
                }
            }
        }
        Spacer(Modifier.height(12.dp))
    }
}
