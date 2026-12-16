kessa comodo : 'sala';

quptys temp : 18;

daor intensidade : 0.25;


hen !temp < 20! {
    BEVILZA(comodo);
} ka {
    AEKSIO(comodo);
}


mirro !intensidade < 0.75! {
    RAPULI(intensidade);
    intensidade : intensidade + 0.25;
}

erro sintatico "quptys contador = 0
daor intensidade = 0.25

mirro (contador < 3) {
    BEVILZA("escritorio")
    RAPULI(intensidade + )
    contador = contador + 1
}

hen (contador == 3) {
    AEKSIO("escritorio")
}
"