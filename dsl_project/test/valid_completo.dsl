kessa prefixo : "quarto ";
kessa comodo : prefixo + 'principal';
quptys temperatura : 28;
quptys ajuste : --3;
daor media : (temperatura + ajuste) / 2;
daor luz : 0.25;

hen !temperatura >= 25 && media > 10.0! {
    quptys temperatura : 19;
    BEVILZA(comodo);
} ka {
    AEKSIO(comodo);
}

hen !temperatura < 20 || luz == 0.0! {
    BEVILZA('cozinha');
} ka {
    AEKSIO('cozinha');
}

mirro !luz <= 0.75! {
    RAPULI(luz);
    luz : luz + 0.25;
}
