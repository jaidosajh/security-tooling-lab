rule Portfolio_Synthetic_Marker
{
    meta:
        description = "Detects an intentionally planted benign lab marker"
        scope = "Synthetic fixture only"
    strings:
        $marker = "PORTFOLIO_LAB_MARKER_2026" ascii
    condition:
        $marker
}
