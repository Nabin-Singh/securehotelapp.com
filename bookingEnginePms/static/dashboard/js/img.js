//console.log("Hello")
$('#room_image_url').on('change', function() { //on file input change

    if (window.File && window.FileReader && window.FileList && window.Blob) //check File API supported browser
    {
        var previewCanvas = $('#thumb-output').html('');
        var data = $(this)[0].files;
        previewImage(previewCanvas, data);
    } else {
        alert("Your browser doesn't support File API!"); //if File API is absent
    }
});

$('#banner_image').on('change', function() { //on file input change
    console.log("Upload Logo");
    if (window.File && window.FileReader && window.FileList && window.Blob) //check File API supported browser
    {
        var previewCanvas = $('#thumb-output2').html('');
        var data = $(this)[0].files;
        previewImage(previewCanvas, data);
    } else {
        alert("Your browser doesn't support File API!"); //if File API is absent
    }
});


$('#hotel_logo').on('change', function() { //on file input change
    console.log("Upload Logo");
    if (window.File && window.FileReader && window.FileList && window.Blob) //check File API supported browser
    {
        var previewCanvas = $('#thumb-output').html('');
        var data = $(this)[0].files;
        previewImage(previewCanvas, data);
    } else {
        alert("Your browser doesn't support File API!"); //if File API is absent
    }
});



function previewImage(previewCanvas, data) {
    $.each(data, function(index, file) { //loop though each file
        if (/(\.|\/)(gif|jpe?g|png)$/i.test(file.type)) { //check supported file type
            var fRead = new FileReader(); //new filereader
            // console.log(fRead);
            fRead.onload = (function(file) { //trigger function on successful read
                return function(e) {
                    var img = $('<img/>').addClass('thumb').attr('src', e.target.result); //create image element 
                    previewCanvas.append(img); //append image to output element
                    // console.log(previewCanvas);
                };
            })(file);
            fRead.readAsDataURL(file); //URL representing the file's data.
        }
    });
}