(function(){
  "use strict";
  var C = window.NDZ || {};
  document.documentElement.classList.add("js");
  function wa(msg){ return "https://wa.me/" + C.whatsapp + "?text=" + encodeURIComponent(msg || C.msgPadrao); }
  document.querySelectorAll("[data-wa]").forEach(function(a){
    a.href = wa(a.getAttribute("data-wa") || ""); a.target = "_blank"; a.rel = "noopener";
  });
  // header
  var hdr = document.querySelector(".hdr");
  function onScroll(){ hdr && hdr.classList.toggle("scrolled", window.scrollY > 20); }
  onScroll(); window.addEventListener("scroll", onScroll, {passive:true});
  // menu mobile
  var b = document.querySelector(".burger"), nav = document.getElementById("nav");
  if (b && nav){
    b.addEventListener("click", function(){
      var o = nav.classList.toggle("open"); b.setAttribute("aria-expanded", o);
    });
    nav.addEventListener("click", function(e){ if(e.target.tagName==="A"){ nav.classList.remove("open"); b.setAttribute("aria-expanded","false"); }});
    document.addEventListener("keydown", function(e){ if(e.key==="Escape"){ nav.classList.remove("open"); b.setAttribute("aria-expanded","false"); }});
  }
  // fotos ausentes -> fallback com a marca
  document.querySelectorAll(".ph img").forEach(function(img){
    function miss(){ img.parentElement.classList.add("no-photo"); }
    if (img.complete && img.naturalWidth === 0) miss();
    img.addEventListener("error", miss);
  });
  // reveal
  var els = document.querySelectorAll(".rv");
  if ("IntersectionObserver" in window){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add("in"); io.unobserve(e.target);} }); }, {threshold:.12});
    els.forEach(function(el){ io.observe(el); });
  } else { els.forEach(function(el){ el.classList.add("in"); }); }
  // formulario -> WhatsApp
  var form = document.getElementById("form-contato");
  if (form){
    var rules = {
      nome: function(v){ return v.trim().length >= 3 ? "" : "Informe seu nome completo."; },
      telefone: function(v){ var d=v.replace(/\D/g,""); return d.length>=10 && d.length<=13 ? "" : "Informe um telefone válido com DDD."; },
      interesse: function(v){ return v ? "" : "Escolha uma opção."; }
    };
    function check(name){
      var f = form.elements[name]; if(!f) return true;
      var m = rules[name] ? rules[name](f.value) : "";
      f.setAttribute("aria-invalid", m ? "true" : "false");
      var e = document.getElementById("err-"+name); if(e) e.textContent = m;
      return !m;
    }
    Object.keys(rules).forEach(function(n){ form.elements[n].addEventListener("blur", function(){ check(n); }); });
    form.addEventListener("submit", function(e){
      e.preventDefault();
      var ok = Object.keys(rules).map(check).every(Boolean);
      if(!ok){ var bad = form.querySelector('[aria-invalid="true"]'); bad && bad.focus(); return; }
      var t = form.elements;
      var msg = "Olá! Meu nome é " + t.nome.value.trim() + ". Quero agendar uma aula experimental no NDZ Exclusive Training. Tenho interesse em: " + t.interesse.value + ". Meu WhatsApp: " + t.telefone.value.trim() + "." + (t.mensagem.value.trim() ? " Observação: " + t.mensagem.value.trim() : "");
      window.open(wa(msg), "_blank", "noopener");
      var s = document.getElementById("form-ok"); if(s){ s.hidden = false; }
    });
  }
  var y = document.getElementById("ano"); if(y) y.textContent = new Date().getFullYear();
})();
