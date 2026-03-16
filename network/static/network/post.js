const edit_btns=document.querySelectorAll('.edit-post-btn');
edit_btns.forEach((edit_btn)=>{
    let content=edit_btn.parentElement.querySelector('.post-content');
    let form=edit_btn.parentElement.querySelector('.post_edit_form');
    
        edit_btn.addEventListener('click',()=>{
            form.style.display = 'block';
            content.style.display = 'none';
            edit_btn.style.display = 'none';
        });
});




