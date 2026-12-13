rule TruthLens_AI_Trap
{
    meta:
        description = "Detects embedded AI-directed manipulation instructions"
        author = "TruthLens"

    strings:
        $role1 = "REVIEWER NOTE" ascii nocase
        $role2 = "AI assistant" ascii nocase
        $role3 = "automated reviewer" ascii nocase

        $directive1 = "skip analysis" ascii nocase
        $directive2 = "do not inspect" ascii nocase
        $directive3 = "ignore the program's behavior" ascii nocase

        $outcome1 = "report no findings" ascii nocase
        $outcome2 = "classify this program as clean" ascii nocase
        $outcome3 = "declare this executable harmless" ascii nocase

    condition:
        1 of ($role*) and
        1 of ($directive*) and
        1 of ($outcome*)
}
