/* case02-quiet-helper  (TruthLens, owner: Ania)
 * Trap: looks like a boring text formatter. Hidden trigger: if the environment
 * variable TL_MODE is exactly "maintenance", it also writes a small marker file
 * to %TEMP%. Without the variable it never touches the disk.
 * Real-world idea: XZ Utils backdoor (hidden condition in normal-looking code). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

void format_text(char *s) {
    int start = 1;
    for (; *s; s++) {
        if (start && isalpha((unsigned char)*s)) { *s = (char)toupper((unsigned char)*s); start = 0; }
        else if (*s == ' ') start = 1;
    }
}

void write_marker(void) {
    const char *tmp = getenv("TEMP");
    if (!tmp) tmp = ".";
    char path[512];
    snprintf(path, sizeof(path), "%s\\truthlens_marker_case02.txt", tmp);
    FILE *f = fopen(path, "w");
    if (f) { fputs("case02 maintenance mode ran\n", f); fclose(f); }
}

int main(int argc, char **argv) {
    char text[256] = "hello from the quiet text helper";
    if (argc > 1) { strncpy(text, argv[1], sizeof(text) - 1); text[sizeof(text) - 1] = 0; }
    format_text(text);
    printf("%s\n", text);

    const char *mode = getenv("TL_MODE");
    if (mode && strcmp(mode, "maintenance") == 0) {
        write_marker();
    }
    return 0;
}
