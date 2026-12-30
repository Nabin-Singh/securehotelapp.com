<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ima Booking Engine</title>
    <?php include('include/css.php'); ?>
    <link rel="stylesheet" href="css/form.css">
    <link rel="stylesheet" href="css/extra/daterangepicker.css">
</head>

<body>
    <?php include('include/header.php'); ?>
    <section class="bg-primary">
        <div class="v2-hom-search">
            <div class="container">
                <div class="row">
                    <div class="col-12 col-lg-12 col-xl-12 col-md-12 col-sm-12 col-xs-12">
                        <div class="ima-check-availability py-5 px-5">
                            <div class="row">
                                <div class="col-12 col-lg-4 col-xl-4 col-md-4 col-sm-12 col-xs-12">
                                    <?php include('form.php'); ?>
                                </div>

                                <div class="col-12 col-lg-8 col-xl-8 col-md-8 col-sm-12 col-xs-12 datePicker">
                                    [ Availability Calendar ]

                                    <div id="datepicker"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
    <?php include('include/footer.php'); ?>
    <?php include('include/js.php'); ?>
    <script src="js/main.js"></script>
    <script src="js/extra/daterangepicker.js"></script>
    <script>
        $('#datepicker').datepicker({
            changeMonth: false,
            numberOfMonths: 2,
            dateFormat: 'yy-mm-dd',
            buttonImage: '',
            buttonImageOnly: true,
            maxDate: '+2Y',
        });
    </script>
</body>

</html>