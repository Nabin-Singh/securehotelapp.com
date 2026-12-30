<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ima Booking Engine</title>
    <?php include('include/css.php'); ?>
    <link rel="stylesheet" href="css/form.css">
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
                                <div class="col-12 col-xl-7 col-lg-7 col-md-7 col-sm-12 col-xs-12 marginBottom">
                                    <div class="tour_right ima-roomBox-border">
                                        <h3>Guest Information</h3>
                                        <form action="" method="post" class="bookingForm">
                                            <div class="row">
                                                <div class="col-12 col-xl-6 col-lg-6 col-md-6 col-sm-12 col-xs-12 mb-3">
                                                    <label class="label-text">First Name <span class="text-danger">*</span></label>
                                                    <div class="form-group">
                                                        <input type="text" id="guest_first_name" name="guest_first_name" placeholder="Enter Your First Name">
                                                    </div>
                                                </div>
                                                <div class="col-12 col-xl-6 col-lg-6 col-md-6 col-sm-12 col-xs-12 mb-3">
                                                    <label class="label-text">Last Name <span class="text-danger">*</span></label>
                                                    <div class="form-group">
                                                        <input type="text" id="guest_last_name" name="guest_last_name" placeholder="Enter Your Last Name">
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="row">
                                                <div class="col-12 col-xl-6 col-lg-6 col-md-6 col-sm-12 col-xs-12 mb-3">
                                                    <label class="label-text">Email Address <span class="text-danger">*</span></label>
                                                    <div class="form-group">
                                                        <input type="text" id="guest_email_id" name="guest_email_id" placeholder="Enter Your Email Address">
                                                    </div>
                                                </div>
                                                <div class="col-12 col-xl-6 col-lg-6 col-md-6 col-sm-12 col-xs-12 mb-3">
                                                    <label class="label-text">Contact Number <span class="text-danger">*</span></label>
                                                    <div class="form-group">
                                                        <input type="text" id="guest_phone_number" name="guest_phone_number" placeholder="Enter Your Contact Number">
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="row">
                                                <div class="col-12 col-xl-12 col-lg-12 col-md-12 col-sm-12 col-xs-12 mb-3">
                                                    <label class="label-text">Special Requests<span class="text-danger">*</span></label>
                                                    <div class="form-group">
                                                        <textarea id="guest_phone_number" name="guest_phone_number" placeholder="Ex. Pick & Drop Details, Check-In Iime, Special Requests etc."></textarea>
                                                    </div>
                                                </div>
                                            </div>
                                            <div class="row">
                                                <div class="col-12 col-xl-12 col-lg-12 col-md-12 col-sm-12 col-xs-12">
                                                    <button type="submit" class="btn btn-danger w-100" name="guest_book_now" id="guest_book_now">Book Now</button>
                                                </div>
                                            </div>
                                        </form>
                                    </div>
                                </div>
                                <div class="col-12 col-xl-5 col-lg-5 col-md-5 col-sm-12 col-xs-12">
                                    <div class="tour_right tour_rela tour-ri-com" id="stickyForm">
                                        <h3>booking summary</h3>
                                        <div class="ima-check-availability">
                                        </div>
                                    </div>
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
</body>

</html>