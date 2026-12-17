#include <stdio.h>
#include "hocdec.h"
extern int nrnmpi_myid;
extern int nrn_nobanner_;

extern "C" void _TsodyksMarkram_AMPA_NMDA_reg(void);
extern "C" void _vecevent_reg(void);

extern "C" void modl_reg() {
  if (!nrn_nobanner_) if (nrnmpi_myid < 1) {
    fprintf(stderr, "Additional mechanisms from files\n");
    fprintf(stderr, " \"/var/folders/r3/20vxfkdn06q1gs5plztt2_bm0000gn/T/tmp.VN4DlPK1lb/TsodyksMarkram_AMPA_NMDA.mod\"");
    fprintf(stderr, " \"/var/folders/r3/20vxfkdn06q1gs5plztt2_bm0000gn/T/tmp.VN4DlPK1lb/vecevent.mod\"");
    fprintf(stderr, "\n");
  }
  _TsodyksMarkram_AMPA_NMDA_reg();
  _vecevent_reg();
}
