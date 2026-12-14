def informe_teletrabajo(
    dias_ofi,
    dias_casa,
    deficit_previo=0,
    dias_semana_oficina=None,
    dias_laborables_semana=5,
):
    dias_transcurridos = dias_ofi + dias_casa

    if dias_transcurridos == 0:
        print("No hay días registrados.")
        return

    # 1. ESTADO ACTUAL DEL AÑO
    ofi_ideal = dias_transcurridos * 0.40
    casa_ideal = dias_transcurridos * 0.60

    pct_ofi = (dias_ofi / dias_transcurridos) * 100
    pct_casa = (dias_casa / dias_transcurridos) * 100

    # Balance respecto a lo ideal del año actual
    diferencia_ofi_actual = dias_ofi - ofi_ideal

    # Balance incluyendo el déficit arrastrado
    balance_total = diferencia_ofi_actual - deficit_previo

    estado = "EXCESO" if balance_total >= 0 else "DÉFICIT"

    print("=" * 60)
    print("        INFORME DE TELETRABAJO (40% Oficina / 60% Casa)        ")

    print(f"\nESTADO ACTUAL ({dias_transcurridos} DÍAS DE ESTE AÑO)")
    print(
        f"   • Realizados:        {dias_ofi} oficina ({pct_ofi:.2f}%) | "
        f"{dias_casa} casa ({pct_casa:.2f}%)"
    )
    print(
        f"   • Deberías llevar:   {ofi_ideal:.1f} oficina | "
        f"{casa_ideal:.1f} casa"
    )
    print(
        f"   • Estado actual:     {estado} de {abs(balance_total):.1f} días "
        f"(incluyendo déficit previo de {deficit_previo} días)"
    )

    print(f"\nBALANCE GLOBAL: {estado} de {abs(balance_total):.1f} días")
    print(f"   • AÑO ANTERIOR:      -{deficit_previo:.1f} días")
    print(f"   • AÑO ACTUAL:        {diferencia_ofi_actual:+.1f} días")
    print(f"   • TOTAL:             {balance_total:+.1f} días")


informe_teletrabajo(
    dias_ofi=16,
    dias_casa=26,
    deficit_previo=6,
    dias_semana_oficina=3,
)