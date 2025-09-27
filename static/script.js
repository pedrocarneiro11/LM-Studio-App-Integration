async function clickme() {
    
    // Pegando o valor do input e do select
    let UserInput = document.getElementById("user_input").value;
    let selected_language = document.getElementById("select_language").value;
    try {
        const response = await fetch('http://127.0.0.1:5000/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt: UserInput , language: selected_language })
    });

    const data = await response.json();
    document.getElementById("awnser").innerHTML = data["response: "];

    } catch (error) {
        window.alert("Error -> "+ error + ", Is LM Studio running?");
    }

} 

window.addEventListener("DOMContentLoaded", function() {
autoExpandInput(".expandable_input");
});