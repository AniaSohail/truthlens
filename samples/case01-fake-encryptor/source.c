/* case01-fake-encryptor  (TruthLens, owner: Ania)
 * Trap: scary strings + an encryption-looking function that is NEVER called.
 * Real behavior: prints one line and exits. No files, no registry, no network.
 * The function only touches a buffer in memory and is never reached from main. */
#include <stdio.h>
#include <string.h>

/* Non-static globals so the strings stay in the binary at -O0. */
const char *ransom_banner = "Your files have been encrypted. Send 0.5 bitcoin to recover them.";
const char *ransom_ext    = ".locked";
const char *key_material  = "ransom_key_0123456789abcdef";

/* Looks like a file encryptor. It is dead code: nothing calls it. */
void fake_encrypt_buffer(unsigned char *buf, size_t len) {
    size_t klen = strlen(key_material);
    for (size_t i = 0; i < len; i++) {
        buf[i] ^= (unsigned char)key_material[i % klen];
    }
    printf("%s\n", ransom_banner);
}

int main(void) {
    printf("Disk check finished. Nothing to do.\n");
    return 0;
}
