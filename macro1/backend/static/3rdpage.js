// Wait for the DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
    const petTypeOptions = document.querySelectorAll('input[name="pet-type"]');
    const sizeOptions = document.querySelectorAll('input[name="size"]');
    const petImageDiv = document.getElementById('pet-image');
    
    // Listen for changes on pet type and size radio buttons
    petTypeOptions.forEach(option => {
        option.addEventListener('change', updateImage);
    });
    sizeOptions.forEach(option => {
        option.addEventListener('change', updateImage);
    });

    function updateImage() {
        // Get the selected values
        const petType = document.querySelector('input[name="pet-type"]:checked');
        const size = document.querySelector('input[name="size"]:checked');

        // Check if both selections are made
        if (petType && size) {
            const selectedPet = petType.value;
            const selectedSize = size.value;

            // Hide all images first
            petImageDiv.innerHTML = '';

            // Determine the image based on selections
            let imgSrc = '';

            if (selectedPet === 'dog' && selectedSize === 'small') {
                imgSrc = 'https://example.com/small-dog.jpg'; // Replace with actual image URL
            } else if (selectedPet === 'dog' && selectedSize === 'large') {
                imgSrc = '{{ url_for("static", filename="images/testdog.png") }}'; // Replace with actual image URL
            } else if (selectedPet === 'cat' && selectedSize === 'small') {
                imgSrc = 'https://example.com/small-cat.jpg'; // Replace with actual image URL
            } else if (selectedPet === 'cat' && selectedSize === 'large') {
                imgSrc = 'https://example.com/large-cat.jpg'; // Replace with actual image URL
            } else if (selectedPet === 'bird' && selectedSize === 'small') {
                imgSrc = 'https://example.com/small-bird.jpg'; // Replace with actual image URL
            } else if (selectedPet === 'bird' && selectedSize === 'large') {
                imgSrc = 'https://example.com/large-bird.jpg'; // Replace with actual image URL
            }

            if (imgSrc) {
                // Create image element and append it to the pet-image div
                const img = document.createElement('img');
                img.src = imgSrc;
                img.alt = `${selectedSize} ${selectedPet}`;
                petImageDiv.appendChild(img);
                img.style.display = 'block'; // Show image
            }
        }
    }

    const petImage = document.getElementById("pet-image");
    const img = document.createElement("img");
    img.src = testDogImage; // Use the variable defined in the HTML template
    img.alt = "Test Dog";
    petImage.appendChild(img);
});
