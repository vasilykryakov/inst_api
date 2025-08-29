async function makeRequest(url, method = 'GET') {
    let response = await fetch(url, {method})
    if (response.ok) {
        return await response.json();
    } else {
        let error = new Error(response.statusText);
        error.response = response;
        throw error;
    }
}

async function onClick(event) {
    event.preventDefault();

    let link = event.target;
    let url = link.href;
    let data = await makeRequest(url);
    link.classList.toggle("svg-red");

    let span = document.getElementById(`post_${data.pk}`);
    console.log(span)
    span.innerText = data.like_count + ' отметок "Нравится"';
}


function onLoad() {
    let links = document.getElementsByClassName('like');
    for (let link of links) {
        link.addEventListener('click', onClick)
        console.log(link)
    }
}
window.addEventListener('load', onLoad);