document.addEventListener('submit', function(event) {
    event.preventDefault(); // Evita el envío del formulario
    const nombre = document.getElementById('nombre').value;
    const telefono = document.getElementById('telefono').value;
    console.log('Nombre:', nombre);
    console.log('Teléfono:', telefono);
   
    // Aquí puedes agregar la lógica para enviar los datos al servidor si es necesario
});