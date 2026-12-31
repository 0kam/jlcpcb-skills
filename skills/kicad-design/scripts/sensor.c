/* ATtiny202-SS. 3.3 V, J1.2 UPDI. LED on PA7, divider on PA6.
 * R1 = 10k to VCC, TH1 = 10k NTC (B3950) to GND. Nominal thresholds only.
 * For a bench indicator, not an over-temperature protection device.
 */
#include <avr/io.h>

int main(void)
{
    PORTA.OUTCLR = PIN7_bm;
    PORTA.DIRSET = PIN7_bm;
    PORTA.PIN6CTRL = PORT_ISC_INPUT_DISABLE_gc;
    ADC0.CTRLC = ADC_REFSEL_VDDREF_gc | ADC_PRESC_DIV32_gc;
    ADC0.MUXPOS = ADC_MUXPOS_AIN6_gc;
    ADC0.CTRLA = ADC_ENABLE_bm | ADC_RESSEL_10BIT_gc;
    for (;;) {
        ADC0.COMMAND = ADC_STCONV_bm;
        while (!(ADC0.INTFLAGS & ADC_RESRDY_bm)) {}
        uint16_t sample = ADC0.RES;
        ADC0.INTFLAGS = ADC_RESRDY_bm;
        if (sample <= 456) {          /* about 30 C */
            PORTA.OUTSET = PIN7_bm;
        } else if (sample >= 478) {   /* about 28 C */
            PORTA.OUTCLR = PIN7_bm;
        }
    }
}
