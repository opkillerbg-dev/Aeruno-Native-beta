package com.aeruno.nativeprototype.spikewriter

import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.Card
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.health.connect.client.HealthConnectClient
import androidx.health.connect.client.PermissionController
import androidx.health.connect.client.deleteRecords
import androidx.health.connect.client.permission.HealthPermission
import androidx.health.connect.client.records.StepsRecord
import androidx.health.connect.client.records.metadata.Device
import androidx.health.connect.client.records.metadata.Metadata
import java.time.Duration
import java.time.Instant
import java.time.ZoneId
import kotlinx.coroutines.launch

private const val TEST_CLIENT_RECORD_ID = "aeruno-p0-5-d09-overlap-test"
private const val TEST_STEPS = 123L

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: android.os.Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { MaterialTheme { StepWriterScreen() } }
    }
}

@Composable
private fun StepWriterScreen() {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    val writePermission = remember { HealthPermission.getWritePermission(StepsRecord::class) }
    var client by remember { mutableStateOf<HealthConnectClient?>(null) }
    var availability by remember { mutableStateOf("Checking Health Connect…") }
    var granted by remember { mutableStateOf(false) }
    var status by remember { mutableStateOf("No test record has been written.") }
    var showWriteConfirmation by remember { mutableStateOf(false) }

    val permissionLauncher = rememberLauncherForActivityResult(
        contract = PermissionController.createRequestPermissionResultContract()
    ) { permissions ->
        granted = writePermission in permissions
        status = if (granted) "WRITE_STEPS granted. The test record is still not written." else "WRITE_STEPS was not granted."
    }

    LaunchedEffect(Unit) {
        val sdkStatus = runCatching { HealthConnectClient.getSdkStatus(context) }.getOrElse {
            availability = "Could not check Health Connect: ${it.message}"
            return@LaunchedEffect
        }
        availability = "Health Connect status: $sdkStatus"
        if (sdkStatus == HealthConnectClient.SDK_AVAILABLE) {
            client = runCatching { HealthConnectClient.getOrCreate(context) }.getOrElse {
                status = "Could not create the Health Connect client: ${it.message}"
                null
            }
            client?.let { hc ->
                granted = runCatching { writePermission in hc.permissionController.getGrantedPermissions() }.getOrDefault(false)
            }
        }
    }

    Column(
        modifier = Modifier.fillMaxSize().padding(20.dp),
        verticalArrangement = Arrangement.spacedBy(14.dp),
    ) {
        Text("AERUNO · D09 STEP WRITER", style = MaterialTheme.typography.labelLarge)
        Text("Test-only companion app", style = MaterialTheme.typography.headlineMedium)
        Card(modifier = Modifier.fillMaxWidth()) {
            Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("This is not the AERUNO fitness app.", style = MaterialTheme.typography.titleMedium)
                Text("It has its own disposable package ID. WRITE_STEPS is declared here only, for the P0.5 duplicate-source diagnostic. The main AERUNO app never writes steps to Health Connect.")
                Text("This app writes one synthetic 123-step record only after you tap Write and confirm. It can temporarily change the Health Connect total. Use the cleanup button after the test. Revoke WRITE_STEPS in Settings > Health Connect > App permissions when finished.")
                Text(availability)
                Text(if (granted) "WRITE_STEPS permission: granted" else "WRITE_STEPS permission: not granted")
                Text(status)
                Button(
                    onClick = { permissionLauncher.launch(setOf(writePermission)) },
                    enabled = client != null,
                    modifier = Modifier.fillMaxWidth(),
                ) { Text("Request WRITE_STEPS permission") }
                Button(
                    onClick = { showWriteConfirmation = true },
                    enabled = client != null && granted,
                    modifier = Modifier.fillMaxWidth(),
                ) { Text("Write one synthetic test record…") }
                OutlinedButton(
                    onClick = {
                        scope.launch {
                            val hc = client
                            if (hc == null) {
                                status = "Health Connect is unavailable."
                            } else {
                                try {
                                    val hasPermission = writePermission in hc.permissionController.getGrantedPermissions()
                                    if (!hasPermission) {
                                        granted = false
                                        status = "WRITE_STEPS is not granted. Nothing was deleted."
                                    } else {
                                        hc.deleteRecords<StepsRecord>(
                                            recordIdsList = emptyList(),
                                            clientRecordIdsList = listOf(TEST_CLIENT_RECORD_ID),
                                        )
                                        status = "Cleanup requested for only clientRecordId=$TEST_CLIENT_RECORD_ID."
                                    }
                                } catch (e: Exception) {
                                    status = "Cleanup failed: ${e.message ?: e.javaClass.simpleName}"
                                }
                            }
                        }
                    },
                    enabled = client != null && granted,
                    modifier = Modifier.fillMaxWidth(),
                ) { Text("Delete this app's exact test record") }
            }
        }
    }

    if (showWriteConfirmation) {
        AlertDialog(
            onDismissRequest = { showWriteConfirmation = false },
            title = { Text("Write synthetic Health Connect data?") },
            text = {
                Text("This creates or replaces one manual-entry record: 123 steps over a five-minute interval ending now. It can affect step totals shown by other apps until you delete it. Continue only for the D09 test, then use the cleanup button.")
            },
            confirmButton = {
                TextButton(onClick = {
                    showWriteConfirmation = false
                    scope.launch {
                        val hc = client
                        if (hc == null) {
                            status = "Health Connect is unavailable."
                            return@launch
                        }
                        try {
                            val hasPermission = writePermission in hc.permissionController.getGrantedPermissions()
                            if (!hasPermission) {
                                granted = false
                                status = "WRITE_STEPS is no longer granted. No record was written."
                                return@launch
                            }
                            val end = Instant.now()
                            val start = end.minus(Duration.ofMinutes(5))
                            val zone = ZoneId.systemDefault()
                            val record = StepsRecord(
                                count = TEST_STEPS,
                                startTime = start,
                                startZoneOffset = zone.rules.getOffset(start),
                                endTime = end,
                                endZoneOffset = zone.rules.getOffset(end),
                                metadata = Metadata.manualEntry(
                                    clientRecordId = TEST_CLIENT_RECORD_ID,
                                    clientRecordVersion = 1L,
                                    device = Device(type = Device.TYPE_PHONE),
                                ),
                            )
                            hc.insertRecords(listOf(record))
                            status = "One synthetic record created/replaced. Delete clientRecordId=$TEST_CLIENT_RECORD_ID after D09."
                        } catch (e: Exception) {
                            status = "Synthetic write failed: ${e.message ?: e.javaClass.simpleName}"
                        }
                    }
                }) { Text("Confirm test write") }
            },
            dismissButton = { TextButton(onClick = { showWriteConfirmation = false }) { Text("Cancel") } },
        )
    }
}
