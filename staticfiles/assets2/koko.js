//$('. swal') ida nee labele space tamaba orsida ninia resultadu la

const flashData = $('.swal').data('swal');

if(flashData){
    Swal.fire({
        title: 'Data' + flashData,
        text: 'Manipulasaun data susesu ona',
        type: 'success'
    });
}

//hamoos data Eskola

$(document).on('click', '.btn-hamoos', function(e){
 //hamate href
 e.preventDefault();
 const href =$(this).attr('href');
     Swal.fire({
          title: 'ita hakarak atu hamoos data?',
          text: "se ita hakarak hamoos klick button delete se lae klick cancel!",
          icon: 'warning',
          showCancelButton: true,
          confirmButtonColor: '#3085d6',
          cancelButtonColor: '#d33',
          confirmButtonText: 'hamoos'
        }).then((result) => {
          if (result.isConfirmed) {
          document.location.href=href;
          }
        })
})


//download upload Folder
$(document).on('click', '.btn-download', function(e){
 //hamate href
 e.preventDefault();
 const href =$(this).attr('href');
     Swal.fire({
          title: 'tebes, ita-boot hakarak atu download file husi folder?',
          text: "karik hakarak klick button download se lae klick button cansel",
          icon: 'warning',
          showCancelButton: true,
          confirmButtonColor: '#3085d6',
          cancelButtonColor: '#d33',
          confirmButtonText: 'download'
        }).then((result) => {
          if (result.isConfirmed) {
          document.location.href=href;
          }
        })
})



//download Arquivo
$(document).on('click', '.btn-downloadArquivo', function(e){
 //hamate href
 e.preventDefault();
 const href =$(this).attr('href');
     Swal.fire({
          title: 'tebes, ita-boot hakarak atu download file husi arquivo?',
          text: "karik hakarak klick button download se lae klick button cansel",
          icon: 'warning',
          showCancelButton: true,
          confirmButtonColor: '#3085d6',
          cancelButtonColor: '#d33',
          confirmButtonText: 'download'
        }).then((result) => {
          if (result.isConfirmed) {
          document.location.href=href;
          }
        })
})


//Funsaun atu Delete Dados Funcionario
$(document).on('click', '.btn-hapusFuncionario', function(e){
 //hamate href
 e.preventDefault();
 const href =$(this).attr('href');
     Swal.fire({
          title: 'tebes, ita-boot hakarak atu hamoos data funcionario?',
          text: "karik hakarak klick button delete se lae klick button cansel",
          icon: 'warning',
          showCancelButton: true,
          confirmButtonColor: '#3085d6',
          cancelButtonColor: '#d33',
          confirmButtonText: 'delete'
        }).then((result) => {
          if (result.isConfirmed) {
          document.location.href=href;
          }
        })
})



//Funsaun atu Delete Dados Level Secoms
$(document).on('click', '.btn-hapusLevel', function(e){
 //hamate href
 e.preventDefault();
 const href =$(this).attr('href');
     Swal.fire({
          title: 'tebes, ita-boot hakarak atu hamoos data Level?',
          text: "karik hakarak klick button delete se lae klick button cansel",
          icon: 'warning',
          showCancelButton: true,
          confirmButtonColor: '#3085d6',
          cancelButtonColor: '#d33',
          confirmButtonText: 'delete'
        }).then((result) => {
          if (result.isConfirmed) {
          document.location.href=href;
          }
        })
})




//download View Karta Tama Download
$(document).on('click', '.btn-viewkartatamaDownload', function(e){
 //hamate href
 e.preventDefault();
 const href =$(this).attr('href');
     Swal.fire({
          title: 'tebes, ita-boot hakarak atu download file husi arquivo?',
          text: "karik hakarak klick button download se lae klick button cansel",
          icon: 'warning',
          showCancelButton: true,
          confirmButtonColor: '#3085d6',
          cancelButtonColor: '#d33',
          confirmButtonText: 'download'
        }).then((result) => {
          if (result.isConfirmed) {
          document.location.href=href;
          }
        })
})

//edit

$(document).on('click', '.btn-edit', function(e){
     //hamate href
     e.preventDefault();
     const href =$(this).attr('href');
         Swal.fire({
              title: 'ita hakarak atu hapara process?',
              text: "karik ita hapara, estudante fila fali ba desativa!!",
              icon: 'success',
              showCancelButton: true,
              confirmButtonColor: '#3085d6',
              cancelButtonColor: '#d33',
              confirmButtonText: 'Sim'
            }).then((result) => {
              if (result.isConfirmed) {
              document.location.href=href;
              }
            })
    })





    //------Start Karta Saida------
    //Funsaun atu edit karta Desativa Karta Saida
$(document).on('click', '.btn-ativuKartaSai', function(e) {
    e.preventDefault();
    
    // Get either the href or the form
    const href = $(this).attr('href');
    const form = $(this).closest('form'); // If it's a form submit button
    
    Swal.fire({
        title: 'Tebes, ita-boot hakarak atu Desativa fali button delete Karta Saida ba secretariu??',
        text: "Karik ita Hakarak maka klick button Ativa ou se lae klick Cancel!!",
        icon: 'success',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'desativa'
    }).then((result) => {
        if (result.isConfirmed) {
            if (href) {
                // If it's an href link
                document.location.href = href;
            } else if (form.length) {
                // If it's a form submission
                form.submit();
            }
        }
    })
});




// Funsaun atu edit Desativa 
$(document).on('click', '.btn-desativuKartaSai', function(e) {
    e.preventDefault();
    
    // Get either the href or the form
    const href = $(this).attr('href');
    const form = $(this).closest('form'); // If it's a form submit button
    
    Swal.fire({
        title: 'Tebes, ita-boot hakarak atu Ativa fali button delete Karta Saida ba secretariu??',
        text: "Karik ita Hakarak maka klick button ativa ou se lae klick Cancel!!",
        icon: 'success',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'ativa'
    }).then((result) => {
        if (result.isConfirmed) {
            if (href) {
                // If it's an href link
                document.location.href = href;
            } else if (form.length) {
                // If it's a form submission
                form.submit();
            }
        }
    })
});


 //  -------End Karta Entrada-------







 
    //------Start Karta Entrada------
    //Funsaun atu edit karta Desativa Karta Entrada
$(document).on('click', '.btn-ativuKartaFuncionarioBaSecratari', function(e) {
    e.preventDefault();
    
    // Get either the href or the form
    const href = $(this).attr('href');
    const form = $(this).closest('form'); // If it's a form submit button
    
    Swal.fire({
        title: 'Tebes, ita-boot hakarak atu Desativa fali User neebe input dados karta ba secretariu??',
        text: "Karik ita Hakarak maka klick button desativa ou se lae klick Cancel!!",
        icon: 'success',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'desativa'
    }).then((result) => {
        if (result.isConfirmed) {
            if (href) {
                // If it's an href link
                document.location.href = href;
            } else if (form.length) {
                // If it's a form submission
                form.submit();
            }
        }
    })
});




// Funsaun atu edit Desativa karta Entrada
$(document).on('click', '.btn-desativuKartaFuncionarioBaSecretari', function(e) {
    e.preventDefault();
    
    // Get either the href or the form
    const href = $(this).attr('href');
    const form = $(this).closest('form'); // If it's a form submit button
    
    Swal.fire({
        title: 'Tebes, ita-boot hakarak atu Ativa fali User atu ba input dados Karta ba iha secretariu??',
        text: "Karik ita Hakarak maka klick button ativa ou se lae klick Cancel!!",
        icon: 'success',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'ativa'
    }).then((result) => {
        if (result.isConfirmed) {
            if (href) {
                // If it's an href link
                document.location.href = href;
            } else if (form.length) {
                // If it's a form submission
                form.submit();
            }
        }
    })
});


 //  -------End Karta Entrada-------








    //------Start Ativu Funcionario ba secretariu atu input  dados ------
   
$(document).on('click', '.btn-ativuKartaTama', function(e) {
    e.preventDefault();
    
    // Get either the href or the form
    const href = $(this).attr('href');
    const form = $(this).closest('form'); // If it's a form submit button
    
    Swal.fire({
        title: 'Tebes, ita-boot hakarak atu Desativa fali button delete Karta Entrada ba secretariu??',
        text: "Karik ita Hakarak maka klick button Ativa ou se lae klick Cancel!!",
        icon: 'success',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'desativa'
    }).then((result) => {
        if (result.isConfirmed) {
            if (href) {
                // If it's an href link
                document.location.href = href;
            } else if (form.length) {
                // If it's a form submission
                form.submit();
            }
        }
    })
});




// Funsaun atu edit Desativa karta Entrada
$(document).on('click', '.btn-desativuKartaTama', function(e) {
    e.preventDefault();
    
    // Get either the href or the form
    const href = $(this).attr('href');
    const form = $(this).closest('form'); // If it's a form submit button
    
    Swal.fire({
        title: 'Tebes, ita-boot hakarak atu Ativa fali button delete Karta Entrada ba secretariu??',
        text: "Karik ita Hakarak maka klick button ativa ou se lae klick Cancel!!",
        icon: 'success',
        showCancelButton: true,
        confirmButtonColor: '#3085d6',
        cancelButtonColor: '#d33',
        confirmButtonText: 'ativa'
    }).then((result) => {
        if (result.isConfirmed) {
            if (href) {
                // If it's an href link
                document.location.href = href;
            } else if (form.length) {
                // If it's a form submission
                form.submit();
            }
        }
    })
});


 //------Start Desativu Funcionario ba secretariu atu input  dados ------













    // edit process ba secretario halo pagamentu
     $(document).ready(function() {
        $('#editForm').on('submit', function(e) {
            e.preventDefault();

            Swal.fire({
                title: 'tebes, ita-boot hakarak atu Ativa estudante ba halo pagamentu???',
                text: "karik ita Ativa maka ita send estudante nia nre ba halo pagamentu!!",
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                confirmButtonText: 'Sim, Atualiza!',
                cancelButtonText: 'Kansela'
            }).then((result) => {
                if (result.isConfirmed) {
                    // Submit the form
                    this.submit();
                }
            });
        });
    });
   


    // edit paid ba secretario halo pagamentu
     $(document).ready(function() {
        $('#editForm1').on('submit', function(e) {
            e.preventDefault();

            Swal.fire({
                title: 'tebes, ita-boot hakarak atu aprova estudante hodi sai husi administrasaun???',
                text: "karik ita Aprova ona maka  estudante nia naran sei la eziste ona iha administrasaun!!",
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                confirmButtonText: 'Sim!',
                cancelButtonText: 'Lae!'
            }).then((result) => {
                if (result.isConfirmed) {
                    // Submit the form
                    this.submit();
                }
            });
        });
    });
   

   
    // edit Admin Atu  desativa estudante nia naran
     $(document).ready(function() {
        $('#editFormAdmin1').on('submit', function(e) {
            e.preventDefault();

            Swal.fire({
                title: 'tebes, ita-boot hakarak atu Ativa fila fali estudante nia naran???',
                text: "karik ita Click Desativa maka ita ativa fila fali estudante nia naran!!",
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                confirmButtonText: 'Sim, Atualiza!',
                cancelButtonText: 'Kansela'
            }).then((result) => {
                if (result.isConfirmed) {
                    // Submit the form
                    this.submit();
                }
            });
        });
    });


    // edit Admin Atu ativa  estudante nia naran
     $(document).ready(function() {
        $('#editFormAdmin2').on('submit', function(e) {
            e.preventDefault();

            Swal.fire({
                title: 'tebes, ita-boot hakarak atu Desativa fila fali estudante nia naran???',
                text: "karik ita Click Ativa maka ita Desativa fila fali estudante nia naran!!",
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                confirmButtonText: 'Sim!',
                cancelButtonText: 'lae'
            }).then((result) => {
                if (result.isConfirmed) {
                    // Submit the form
                    this.submit();
                }
            });
        });
    });
   




    // Secretariu  send estudante sira neebe la selu fulan tolu ba kordenador
     $(document).ready(function() {
        $('#btn-aprove').on('submit', function(e) {
            e.preventDefault();

            Swal.fire({
                title: 'tebes, ita-boot hakarak atu Desativa fila fali estudante nia naran???',
                text: "karik ita Click Ativa maka ita Desativa fila fali estudante nia naran!!",
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                confirmButtonText: 'Sim!',
                cancelButtonText: 'lae'
            }).then((result) => {
                if (result.isConfirmed) {
                    // Submit the form
                    this.submit();
                }
            });
        });
    });



    // Cordenador klik button aprove hodi desativa  estudante sira nia naran
     $(document).ready(function() {
        $('#btn-aproveAdmin').on('submit', function(e) {
            e.preventDefault();

            Swal.fire({
                title: 'tebes, ita-boot hakarak atu Desativa estudante ida-nee nia naran???',
                text: "karik ita-boot Click maka automatic desativa estudante nia naran!!",
                icon: 'warning',
                showCancelButton: true,
                confirmButtonColor: '#3085d6',
                cancelButtonColor: '#d33',
                confirmButtonText: 'Sim!',
                cancelButtonText: 'lae'
            }).then((result) => {
                if (result.isConfirmed) {
                    // Submit the form
                    this.submit();
                }
            });
        });
    });
   

   