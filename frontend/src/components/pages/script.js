// Folder: frontend/src/components/pages
// File: script.js

function execCmd(command, value = null) {
    document.execCommand(command, false, value);
}

function uploadImage() {
    const input = document.getElementById('imageUpload');
    const file = input.files[0];
    const reader = new FileReader();
    reader.onload = function (e) {
        const img = document.createElement('img');
        img.src = e.target.result;
        img.style.maxWidth = '100%';
        img.contentEditable = true;
        img.setAttribute('draggable', true);
        img.addEventListener('click', () => resizeImage(img));
        document.getElementById('editor').appendChild(img);
    };
    reader.readAsDataURL(file);
}

function resizeImage(img) {
    img.style.resize = 'both';
    img.style.overflow = 'auto';
}

function saveContent() {
    const content = document.getElementById('editor').innerHTML;
    localStorage.setItem('savedContent', content);
    alert('Content saved!');
}

function loadContent() {
    const content = localStorage.getItem('savedContent');
    if (content) {
        document.getElementById('editor').innerHTML = content;
    } else {
        alert('No content to load!');
    }
}
