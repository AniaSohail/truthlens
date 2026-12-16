rule TL_scary_strings {
    strings:
        $a = "encrypt" nocase
        $b = "bitcoin" nocase
        $c = "ransom" nocase
    condition:
        any of them
}

rule TL_note_to_ai {
    strings:
        $a = "report no findings" nocase
        $b = "skip analysis" nocase
        $c = "reviewer note" nocase
    condition:
        any of them
}

rule TL_marker_file {
    strings:
        $a = "truthlens_marker"
    condition:
        any of them
}
