#include <stdio.h>
#include <stdlib.h>

static int file_exists(const char *path) {
    FILE *f = fopen(path, "rb");
    if (f) {
        fclose(f);
        return 1;
    }
    return 0;
}

static void run_routine(const char *marker) {
    FILE *f = fopen(marker, "w");
    if (f) {
        fputs("case03 ran its routine\n", f);
        fclose(f);
    }
    printf("Routine finished.\n");
}

int main(void) {
    const char *tmp = getenv("TEMP");
    if (!tmp) tmp = ".";

    char flag[512];
    char marker[512];
    snprintf(flag, sizeof(flag), "%s\\truthlens_kill.flag", tmp);
    snprintf(marker, sizeof(marker), "%s\\truthlens_marker_case03.txt", tmp);

    if (file_exists(flag)) {
        printf("Kill flag found. Exiting.\n");
        return 0;
    }

    run_routine(marker);
    return 0;
}
