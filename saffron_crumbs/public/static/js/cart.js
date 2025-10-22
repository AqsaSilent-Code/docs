(function(){
  const KEY = 'sc_cart_v1';
  function getCart(){
    try{ return JSON.parse(localStorage.getItem(KEY) || '[]'); }catch{ return []; }
  }
  function saveCart(items){ localStorage.setItem(KEY, JSON.stringify(items)); }
  function addToCart(item){
    const items = getCart();
    const idx = items.findIndex(x => x.id === item.id);
    if(idx >= 0){ items[idx].qty = (items[idx].qty||1) + 1; }
    else { items.push({ ...item, qty: 1 }); }
    saveCart(items);
    toast('Added to cart');
  }
  function toast(msg){
    let t = document.createElement('div');
    t.textContent = msg; t.style.cssText = 'position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#333;color:#fff;padding:.6rem 1rem;border-radius:10px;z-index:99;';
    document.body.appendChild(t);
    setTimeout(()=>t.remove(), 1500);
  }
  window.addToCart = addToCart;
})();
