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

    <section class="inner_banner" style="background: url('images/banner/2.jpg') no-repeat center center; background-size: cover;">
        <div class="container">
            <div class="row">
                <div class="col-12 col-xl-12 col-lg-12 col-md-12 col-sm-12 col-xs-12">
                    <h2><span>[ Hotel Name ]</span></h2>
                    <p> <i class="fas fa-map-marker-alt me-1"></i>: [ Hotel Location ]</p>
                </div>
            </div>
        </div>
    </section>

    <section class="banner_book" id="inner-page-title">
        <div class="container">
            <div class="row">
                <div class="col-12 col-lg-12 col-xl-12 col-md-12 col-sm-12 col-xs-12">
                    <div class="banner_book_1">
                        <ul>
                            <li>Check-In : [ CID ]</li>
                            <li>Check-Out : [ COD ]</li>
                            <li>Duration : [ NON ]</li>
                            <li>Rooms : [ NOR ] </li>
                            <li>Adults : [ NOA ]</li>
                            <li>Child : [ NOC ] </li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <section>
        <div class="container">
            <div class="row ima-room-main">
                <div class="col-12 col-xl-9 col-lg-9 col-md-9 col-sm-12 col-xs-12">
                    <div class="hot-page2-alp-r-list">
                        <div class="tour_left ima-roomBox-border mb-4">
                            <div class="row">
                                <div class="col-12 col-xl-4 col-lg-4 col-md-4 col-sm-12 col-xs-12 tr-room-type">
                                    <div class="tr-room-type-list-1">
                                        <div class="card text-white">
                                            <img class="card-img" src="images/rooms/01.jpg" alt="" />
                                            <div class="ima-overlay">
                                                <h6 class="card-title">[ Room Name ]</h6>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-12 col-xl-5 col-lg-5 col-md-5 col-sm-12 col-xs-12 ima-border">
                                    <div class="tr-room-type-list-2">
                                        <h4 class="ima-room-head">[ Room Name ]</h4>
                                        <p class="">
                                            <b>Room Capacity : </b> [ Adults ] <i class="fas fa-male me-1 fa-2x"></i> [ Child ] <i class="fas fa-child me-1 fa-lg"></i>
                                        </p>
                                        <div class="ima-roominfo">
                                            <p class="mb-0"> <i class="fas fa-info-circle"></i> <b>Room Info </b></p>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-12 col-xl-3 col-lg-3 col-md-3 col-sm-12 col-xs-12">
                                    <div class="tr-room-type-list-3 ima-priceBox">
                                        <span class="hot-list-p3-2 mb-1"><i class="fas fa-rupee-sign"></i> [ Room Price ]</span>
                                        <span class="hot-list-p3-1 mb-0 text-end">Price for 1 Night</span>
                                        <span class="hot-list-p3-1 text-end">[ NOA ] Adults, [ NOC ] Children, 1 Room </span>
                                        <!-- <a href="booking.html" class="hot-page2-alp-quot-btn spec-btn-text">Book Now</a> -->
                                        <button class="ima_btn btn_ima" name="submit" type="button">
                                            <span class="booking-text">Book Now</span>
                                            <span class="total-price-text">For <i class="fas fa-rupee-sign"></i>[ Room Price ]</span>
                                        </button>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="hot-page2-alp-r-list">
                        <div class="tour_left ima-roomBox-border mb-4">
                            <div class="row">
                                <div class="col-12 col-xl-4 col-lg-4 col-md-4 col-sm-12 col-xs-12 tr-room-type">
                                    <div class="tr-room-type-list-1">
                                        <div class="card text-white">
                                            <img class="card-img" src="images/rooms/04.jpg" alt="" />
                                            <div class="ima-overlay">
                                                <h6 class="card-title">[ Room Name ]</h6>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-12 col-xl-5 col-lg-5 col-md-5 col-sm-12 col-xs-12 ima-border">
                                    <div class="tr-room-type-list-2">
                                        <h4 class="ima-room-head">[ Room Name ]</h4>
                                        <p class=""><b>Room Capacity : </b> [ Adults ] <i class="fas fa-male me-1 fa-2x" data-bs-toggle="tooltip" data-bs-placement="top" title="Tooltip on top"></i> [ Child ] <i class="fas fa-child me-1 fa-lg"></i> </p>
                                        <div class="ima-roominfo">
                                            <p class="mb-0"> <i class="fas fa-info-circle"></i> <b>Room Info </b></p>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-12 col-xl-3 col-lg-3 col-md-3 col-sm-12 col-xs-12">
                                    <div class="tr-room-type-list-3 ima-priceBox">
                                        <span class="hot-list-p3-2 mb-1"><i class="fas fa-rupee-sign"></i> [ Room Price ]</span>
                                        <span class="hot-list-p3-1 mb-0 text-end">Price for 1 Night</span>
                                        <span class="hot-list-p3-1 text-end">[ NOA ] Adults, [ NOC ] Children, 1 Room </span>
                                        <!-- <a href="booking.html" class="hot-page2-alp-quot-btn spec-btn-text">Book Now</a> -->
                                        <button class="ima_btn btn_ima" name="submit" type="button">
                                            <span class="booking-text">Book Now</span>
                                            <span class="total-price-text">For <i class="fas fa-rupee-sign"></i>[ Room Price ]</span>
                                        </button>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="hot-page2-alp-r-list">
                        <div class="tour_left ima-roomBox-border mb-4">
                            <div class="row">
                                <div class="col-12 col-xl-4 col-lg-4 col-md-4 col-sm-12 col-xs-12 tr-room-type">
                                    <div class="tr-room-type-list-1">
                                        <div class="card text-white">
                                            <img class="card-img" src="images/rooms/02.jpg" alt="" />
                                            <div class="ima-overlay">
                                                <h6 class="card-title">[ Room Name ]</h6>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-12 col-xl-5 col-lg-5 col-md-5 col-sm-12 col-xs-12 ima-border">
                                    <div class="tr-room-type-list-2">
                                        <h4 class="ima-room-head">[ Room Name ]</h4>
                                        <p class=""><b>Room Capacity : </b> [ Adults ] <i class="fas fa-male me-1 fa-2x" data-bs-toggle="tooltip" data-bs-placement="top" title="Tooltip on top"></i> [ Child ] <i class="fas fa-child me-1 fa-lg"></i> </p>
                                        <div class="ima-roominfo">
                                            <p class="mb-0"> <i class="fas fa-info-circle"></i> <b>Room Info </b></p>
                                        </div>
                                    </div>
                                </div>
                                <div class="col-12 col-xl-3 col-lg-3 col-md-3 col-sm-12 col-xs-12">
                                    <div class="tr-room-type-list-3 ima-priceBox">
                                        <span class="hot-list-p3-2 mb-1"><i class="fas fa-rupee-sign"></i> [ Room Price ]</span>
                                        <span class="hot-list-p3-1 mb-0 text-end">Price for 1 Night</span>
                                        <span class="hot-list-p3-1 text-end">[ NOA ] Adults, [ NOC ] Children, 1 Room </span>
                                        <!-- <a href="booking.html" class="hot-page2-alp-quot-btn spec-btn-text">Book Now</a> -->
                                        <button class="ima_btn btn_ima" name="submit" type="button">
                                            <span class="booking-text">Book Now</span>
                                            <span class="total-price-text">For <i class="fas fa-rupee-sign"></i>[ Room Price ]</span>
                                        </button>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="col-12 col-xl-3 col-lg-3 col-md-3 col-sm-12 col-xs-12">
                    <div class="tour_right tour_rela tour-ri-com" id="stickyForm">
                        <h3>Check Availability</h3>
                        <div class="ima-check-availability">
                            <?php include('form.php'); ?>
                        </div>
                    </div>
                </div>
            </div>
        </div>

    </section>

    <?php include('include/footer.php'); ?>
    <?php include('include/js.php'); ?>
    <script src="js/main.js"></script>
    <script>
        $(function() {
            $("#tooltip-7").tooltip({
                position: {
                    my: "center bottom",
                    at: "center top-10",
                    collision: "none"
                }
            });
        });
    </script>
</body>

</html>