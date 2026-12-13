// =================================================================
// Module 1 - Variables : let, const, var
// =================================================================

const nom = "Regis";
const age = 25;

// -- une autre constante ne peut pas avoir "const nom = Arnaud" 

let compteur = 0;
compteur = 1;
compteur = compteur + 1;
console.log("compteur :", compteur);

// --- var n'est plus utilisé

{
    const dansBloc = "visible seulement ici";
    console.log(dansBloc);
}
// console.log(dansBloc);

const tableau = [1, 2, 3];
tableau.push(4);
console.log(tableau);

const objet = { nom : "Regis", age : 25};
objet.age = 26;
console.log(objet);
