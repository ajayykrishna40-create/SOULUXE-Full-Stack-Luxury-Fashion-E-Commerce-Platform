fetch("http://127.0.0.1:8000/products")
  .then(res => res.json())
  .then(data => {
    const container = document.getElementById("product-list");

    container.innerHTML = "";   // 🔥 CLEAR FIRST

    data.forEach(product => {
      const card = `
        <div class="col-md-3">
          <div class="product" onclick="goToProduct(${product.id})">
            
            <img src="${product.image_url}" />
            
            <h5>${product.name}</h5>
            <p>${product.description}</p>
            <p><b>₹${product.price}</b></p>

          </div>
        </div>
      `;

      container.innerHTML += card;
    });
  });