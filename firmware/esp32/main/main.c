#include "sensor_mock.h"
#include <stdio.h>

/*
 * CivicSense Access — Optional ESP32 Firmware Scaffold (C / ESP-IDF)
 * Do not flash without verifying actual board, pin mapping, and electrical spec.
 */
void app_main(void) {
    civicsense_device_status_t status;
    civicsense_device_init(&status);
    printf("CivicSense ESP32 scaffold v%s state=%s battery=%d\n",
           status.firmware_version,
           status.connection_state,
           status.battery_percent);
}
