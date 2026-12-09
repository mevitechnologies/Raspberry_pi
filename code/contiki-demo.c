#include "contiki.h"
#include "sys/log.h"

#define LOG_MODULE "Demo"
#define LOG_LEVEL LOG_LEVEL_INFO

PROCESS(sensor_demo, "Periodic sensor demo");
AUTOSTART_PROCESSES(&sensor_demo);

PROCESS_THREAD(sensor_demo, ev, data)
{
  static struct etimer timer;
  static int count;
  PROCESS_BEGIN();
  etimer_set(&timer, CLOCK_SECOND * 2);
  while(1) {
    PROCESS_WAIT_EVENT_UNTIL(etimer_expired(&timer));
    count++;
    LOG_INFO("Sample %d: simulated sensor event\n", count);
    etimer_reset(&timer);
  }
  PROCESS_END();
}
