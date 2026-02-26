	USE MusicTube;

INSERT INTO `musictube`.`genero`
(`nome`,
`icone`,
`cor`)
VALUES
("Rock", "","red"),
("Pop", "","blue"),
("MPB", "","#FACADA");


INSERT INTO `musictube`.`musica`
(`cantor`,
`duracao`,
`nome`,
`url_imagem`,
`nome_genero`)
VALUES
("Titãs",
"03:20",
"Epitáfio",
"https://funerariapaxrio24h.com.br/wp-content/uploads/2021/10/2021-11-tumulo-de-cemiterio.jpg",
"Rock"),
("Tim Maia",
"02:20",
"Farol",
"https://imgmd.net/images/c_limit%2Cw_1200/v1/guia/2917221/farol-les-eclaireurs.jpg",
"MPB"),
("The Weekend",
"03:24",
"Blinding Lights",
"https://upload.wikimedia.org/wikipedia/pt/thumb/a/a3/Capa_de_Blinding_Lights.png/250px-Capa_de_Blinding_Lights.png", 
"Pop");

