/* Native disclosure controls provide the explorer interaction; JS only keeps it tidy. */
document.addEventListener('DOMContentLoaded',()=>{
  const explorer=document.querySelector('[data-architecture-explorer]');
  if(!explorer)return;
  const items=[...explorer.querySelectorAll('details')];
  items.forEach(item=>item.addEventListener('toggle',()=>{
    if(item.open)items.forEach(other=>{if(other!==item)other.open=false;});
  }));
});
