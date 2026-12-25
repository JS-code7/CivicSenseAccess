#pragma once
#include <stdbool.h>

typedef struct {
    const char* firmware_version;
    const char* connection_state;
    bool button_event_pending;
    int battery_percent; /* -1 means unknown / not connected */
} civicsense_device_status_t;

void civicsense_device_init(civicsense_device_status_t* status);
void civicsense_device_poll(civicsense_device_status_t* status);
