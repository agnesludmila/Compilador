kessa comodo : 'quarto';
quptys horaAtual : 12;
quptys horaLigar : 11;
quptys horaDesligar : 20;
daor intensidade : 0.25;

hen !horaAtual >= horaLigar || horaAtual < horaDesligar! {
    BEVILZA(comodo);
} ka {
    AEKSIO(comodo);
}

mirro !intensidade < 0.50! {
    RAPULI(intensidade);
    intensidade : intensidade + 0.25;
}
