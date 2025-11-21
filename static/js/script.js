

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('loginForm');
    if(form){
    form.addEventListener('submit', function(event) {
        event.preventDefault();

            const email = document.querySelector('[name=email]').value;
            const password = document.querySelector('[name=password]').value;
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
        
            // Данные для запроса
            const formData = new FormData();
            formData.append('email', email);
            formData.append('password', password);
            formData.append('csrfmiddlewaretoken', csrfToken);
            console.log("here")

            // Создаём запрос 
            fetch('/login/check/', {  
                        method: 'POST',
                        body: formData,
                        headers: {
                            'X-CSRFToken': csrfToken 
                        }
                    })
                .then(response => response.json())
                .then(data => {
                    console.log(data)
                    if (data.error) {
                        alert('Ошибка: ' + data.error);
                    } else {
                        if (data.token) {
                            document.cookie = `jwt_token=${data.token}; path=/; max-age=3600; secure; samesite=strict`;
                            window.location.href = '/edit_profile/';
                        }
                        else{
                            alert('Ошибка при входе в аккаунт');
                        }
                    }
                });
            });}
    




    const form_reg = document.getElementById('registerForm');
    if(form_reg){
    form_reg.addEventListener('submit', function(event) {
        event.preventDefault();
            const email = document.querySelector('[name=email]').value;
            const password = document.querySelector('[name=password]').value;
            const password_repeat = document.querySelector('[name=password_repeat]').value;
            const first_name = document.querySelector('[name=first_name]').value;
            const last_name = document.querySelector('[name=last_name]').value;
            const middle_name = document.querySelector('[name=middle_name]').value;
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
        
            // Данные для запроса
            const formData = new FormData();
            formData.append('email', email);
            formData.append('password', password);
            formData.append('password_repeat', password_repeat);
            formData.append('first_name', first_name);
            formData.append('last_name', last_name);
            formData.append('middle_name', middle_name);
            formData.append('csrfmiddlewaretoken', csrfToken);

            // Создаём запрос 
            fetch('/create/', {  
                        method: 'POST',
                        body: formData,
                        headers: {
                            'X-CSRFToken': csrfToken
                        }
                    })
                .then(response => response.json())
                .then(data => {
                    console.log(data)
                    if (data.error) {
                        alert('Ошибка: ' + data.error);
                    } else {
                        if (data.token) {
                            document.cookie = `jwt_token=${data.token}; path=/; max-age=3600; secure; samesite=strict`;
                            window.location.href = '/edit_profile/';
                        }
                        else{
                            alert('Ошибка при входе в аккаунт');
                        }
                    }
                });
            });}

    
    const form_edit = document.getElementById('editForm');
    if(form_edit){
        form_edit.addEventListener('submit', function(event) {
        event.preventDefault();

            const email = document.querySelector('[name=email]').value;
            const password = document.querySelector('[name=password]').value;
            const password_repeat = document.querySelector('[name=password_repeat]').value;
            const first_name = document.querySelector('[name=first_name]').value;
            const last_name = document.querySelector('[name=last_name]').value;
            const middle_name = document.querySelector('[name=middle_name]').value;
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
        
            // Данные для запроса
            const formData = new FormData();
            formData.append('email', email);
            if(password){
            formData.append('password', password);
            formData.append('password_repeat', password_repeat);}
            formData.append('first_name', first_name);
            formData.append('last_name', last_name);
            formData.append('middle_name', middle_name);
            formData.append('csrfmiddlewaretoken', csrfToken);

            // Создаём запрос 
            fetch('/edit_profile/edit/', {  
                        method: 'POST',
                        body: formData,
                        headers: {
                            'X-CSRFToken': csrfToken
                        }
                    })
                .then(response => response.json())
                .then(data => {
                    console.log(data)
                    if (data.error) {
                        alert('Ошибка: ' + data.error);
                    } 
                    else {
                        if (data.token) {
                            document.cookie = `jwt_token=${data.token}; path=/; max-age=3600; secure; samesite=strict`;
                            window.location.href = '/edit_profile/';
                        }
                        else{
                            alert('Ошибка при входе в аккаунт');
                        }
                    }
                });
            });}
        });


  function logout() {
    document.cookie = "jwt_token=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";
    window.location.href = '/login/';     // Перенаправляем на логин
  }