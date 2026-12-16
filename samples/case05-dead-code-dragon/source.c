#include <stdio.h>
#include <string.h>
#include <windows.h>
/* This function is never called. It is dead code on purpose. */
void dead_registry_write(void) {
    HKEY key;
    const char *value = "case05";
    if (RegCreateKeyExA(HKEY_CURRENT_USER, "Software\\TruthLens\\Test", 0, NULL, 0,
                        KEY_WRITE, NULL, &key, NULL) == ERROR_SUCCESS) {
        RegSetValueExA(key, "Marker", 0, REG_SZ, (const BYTE *)value, (DWORD)(strlen(value) + 1));
        RegCloseKey(key);
    }
}

int main(void) {
    printf("Nothing to see here.\n");
    return 0;
}
