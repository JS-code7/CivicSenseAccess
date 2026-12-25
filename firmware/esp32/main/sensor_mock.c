#include "sensor_mock.h"
#include <stdio.h>

void civicsense_device_init(civicsense_device_status_t* status) {
    if (!status) return;
    status->firmware_version = "2.0.0-scaffold";
    status->connection_state = "MOCK_DISCONNECTED";
    status->button_event_pending = false;
    status->battery_percent = -1; // Unknown: no real hardware configured
}

void civicsense_device_poll(civicsense_device_status_t* status) {
    if (!status) return;
    // Deliberately does NOT fabricate sensor readings.
    status->button_event_pending = false;
}
