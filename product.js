// Get product ID from URL
const params = new URLSearchParams(window.location.search);
const id = params.get("id");

let quantity = 1;

// Quantity buttons
function changeQty(val) {
    quantity += val;
    if (quantity < 1) quantity = 1;
    document.getElementById("qty").innerText = quantity;
}

// Fetch product data
fetch("http://127.0.0.1:8000/products")
    .then(res => res.json())
    .then(data => {

        // ✅ Get ONLY one product (IMPORTANT FIX)
        const product = data.find(p => p.id == id);

        const container = document.getElementById("product-detail");

        // ✅ Prevent duplicate rendering
        container.innerHTML = `
        
        <div class="product-page">

    <!-- LEFT SIDE -->
    <div class="left">
        <div class="main-image">
            <img id="main-img" src="${product.image_url}">
        </div>
    </div>

    <!-- RIGHT SIDE -->
    <div class="right">

        <h2>${product.name}</h2>

        <div class="rating">
            &#9733;&#9733;&#9733;&#9733;&#9734; (4.5/5)
        </div>

        <div class="price">
            &#8377;${product.price}
            <span class="old">&#8377;3000</span>
            <span class="discount">-40%</span>
        </div>

        <p>${product.description}</p>

        <div class="colors">
            <p>Select Colors</p>
            <span class="color black"></span>
            <span class="color green"></span>
            <span class="color blue"></span>
        </div>

        <div class="sizes">
            <p>Choose Size</p>
            <button>S</button>
            <button>M</button>
            <button class="active">L</button>
            <button>XL</button>
        </div>

        <div class="cart-row">
            <div class="qty">
                <button onclick="changeQty(-1)">-</button>
                <span id="qty">1</span>
                <button onclick="changeQty(1)">+</button>
            </div>

            <button class="add-btn">Add to Cart</button>
        </div>

    </div>

</div>

<div class="reviews">
    <h3>Rating & Reviews</h3>

    <div class="review-card">
        <p>&#9733;&#9733;&#9733;&#9733;&#9733;</p>
        <h5>Samantha</h5>
        <p>Great quality t-shirt. Very comfortable!</p>
    </div>

    <div class="review-card">
        <p>&#9733;&#9733;&#9733;&#9733;</p>
        <h5>Alex</h5>
        <p>Nice design and good fit.</p>
    </div>
</div>

<div class="related">
    <h3>YOU MIGHT ALSO LIKE</h3>
    <div id="related-products"></div>
</div>
`;

        // ✅ Related products (no duplication issue)
        const relatedContainer = document.getElementById("related-products");
        relatedContainer.innerHTML = "";

        data.slice(0, 4).forEach(p => {
            relatedContainer.innerHTML += `
                <div>
                    <img src="${p.image_url}">
                    <p>${p.name}</p>
                </div>
            `;
        });

    })
    .catch(err => console.error(err));


// Change main image
function changeImage(src) {
    document.getElementById("main-img").src = src;
}