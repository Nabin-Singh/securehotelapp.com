$('.chainID').on('change', function(e) {

    var chainID = $('.chainID').val();
    var AuthToken = $('#AuthToken').val();
    $.ajax({
        method: "GET",

        url: 'http://127.0.0.1:8000/api/hotel/viewall/' + chainID,
        crossDomain: true,
        success: function(data) {
            console.log(JSON.stringify(data));
        },
        error: function(XMLHttpRequest, textStatus, errorThrown) {
            console.log(XMLHttpRequest);
            console.log(textStatus);
            console.log(errorThrown);
        }
    })
});