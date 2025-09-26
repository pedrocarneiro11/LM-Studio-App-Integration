async function clickme() {
    //alert("Button clicked!");
    // document.getElementById("awnser").innerHTML = "Button clicked!";
    // TODO: PEGAR OS DADOS DO INPUT E INSERIR EM UMA VARIÁVEL QUE SERÁ USADA PELA API
    
    // Pegando o valor do input
    let UserInput = document.getElementById("user_input").value;
    try {
        const response = await fetch('http://127.0.0.1:5000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt: UserInput })
    });

    const data = await response.json();
    document.getElementById("awnser").innerHTML = data["response: "];
    //alert(data["response: "]);

    } catch (error) {
        window.alert("Error -> "+ error + ", Is LM Studio running?");
    }

} 

window.addEventListener("DOMContentLoaded", function() {
autoExpandInput(".expandable_input");
});