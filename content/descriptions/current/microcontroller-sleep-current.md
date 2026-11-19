---
dimension: current
item_name: Microcontroller sleep current
content_status: curated
---

A battery-powered sensor may spend most of its life waiting for its next reading. In the STM32L0's Stop mode, the processor pauses and most clocks stop, but a small [real-time clock](https://www.st.com/content/st_com/en/technical-documents/an4759-introduction-to-using-the-hardware-realtime-clock-rtc-and-the-tamper-management-unit-tamp-for-stm32-mcus-stmicroelectronics.html) can keep counting and wake the chip on schedule. At three volts the chip can do that on about one microampere, roughly the current that keeps a quartz watch ticking.
