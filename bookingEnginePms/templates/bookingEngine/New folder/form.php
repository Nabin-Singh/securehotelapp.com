<div class="search-fields-container">
    <div class="contact-form-action">
        <form action="#" method="POST">
            <div class="row mb-2">
                <div class="col-12 col-lg-12 col-xl-12 col-md-12 col-sm-12 col-xs-12 input-box">
                    <label class="label-text">Check-In</label>
                    <div class="form-group">
                        <input type="text" id="from" name="checkin" readonly placeholder="Enter Check In Date">
                    </div>
                </div>
            </div>

            <div class="row mb-2">
                <div class="col-12 col-lg-12 col-xl-12 col-md-12 col-sm-12 col-xs-12 input-box">
                    <label class="label-text">Check-Out</label>
                    <div class="form-group">
                        <input type="text" id="to" name="checkout" readonly placeholder="Enter Check-Out Date">
                    </div>
                </div>
            </div>

            <div class="row mb-2">
                <div class="col-12 col-lg-12 col-xl-12 col-md-12 col-sm-12 col-xs-12">
                    <div class="input-box">
                        <label class="label-text">Nights</label>
                        <div class="form-group">
                            <div class="dropdown dropdown-contain gty-container">
                                <a class="dropdown-toggle dropdown-btn" href="#" role="button" data-toggle="dropdown" aria-expanded="false">
                                    <span class="nights" data-text="Night" data-text-multi="Nights">0 Night</span>
                                </a>
                                <div class="dropdown-menu dropdown-menu-wrap">
                                    <div class="dropdown-item">
                                        <div class="qty-box d-flex align-items-center justify-content-between">
                                            <label>Nights</label>
                                            <div class="qtyBtn d-flex align-items-center">
                                                <div class="qtyDec"><i class="fas fa-minus"></i></div>
                                                <input type="text" name="no_of_nights" id="no_of_nights" readonly="" maxlength="2" min="1" max="99" value="1" class="qty-input">
                                                <div class="qtyInc"><i class="fas fa-plus"></i></div>
                                            </div>
                                        </div>
                                    </div>

                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="row mb-2">
                <div class="col-12 col-lg-12 col-xl-12 col-md-12 col-sm-12 col-xs-12">
                    <div class="input-box">
                        <label class="label-text">Rooms</label>
                        <div class="form-group">
                            <div class="dropdown dropdown-contain gty-container">
                                <a class="dropdown-toggle dropdown-btn" href="#" role="button" data-toggle="dropdown" aria-expanded="false">
                                    <span class="room" data-text="Room" data-text-multi="Rooms">0 Rooms</span>
                                </a>
                                <div class="dropdown-menu dropdown-menu-wrap">
                                    <div class="dropdown-item">
                                        <div class="qty-box d-flex align-items-center justify-content-between">
                                            <label>Rooms</label>
                                            <div class="qtyBtn d-flex align-items-center">
                                                <div class="qtyDec"><i class="fas fa-minus"></i></div>
                                                <input type="text" name="no_of_rooms" id="no_of_rooms" readonly="" maxlength="2" value="1" class="qty-input">
                                                <div class="qtyInc"><i class="fas fa-plus"></i></div>
                                            </div>
                                        </div>
                                    </div>

                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="row mb-2">
                <div class="col-12 col-lg-12 col-xl-12 col-md-12 col-sm-12 col-xs-12">
                    <div class="input-box">
                        <label class="label-text">Guests</label>
                        <div class="form-group">
                            <div class="dropdown dropdown-contain gty-container">
                                <a class="dropdown-toggle dropdown-btn" href="#" role="button" data-toggle="dropdown" aria-expanded="false">
                                    <span class="adult" data-text="Adult" data-text-multi="Adults">0 Adult</span>
                                    -
                                    <span class="children" data-text="Child" data-text-multi="Children">0 Children</span>
                                </a>
                                <div class="dropdown-menu dropdown-menu-wrap">
                                    <div class="dropdown-item">
                                        <div class="qty-box d-flex align-items-center justify-content-between">
                                            <label>Adults</label>
                                            <div class="qtyBtn d-flex align-items-center">
                                                <div class="qtyDec"><i class="fas fa-minus"></i></div>
                                                <input type="text" name="adult_number" id="adult_number" readonly="" maxlength="2" value="1">
                                                <div class="qtyInc"><i class="fas fa-plus"></i></div>
                                            </div>
                                        </div>
                                    </div>
                                    <div class="dropdown-item">
                                        <div class="qty-box d-flex align-items-center justify-content-between">
                                            <label>Children</label>
                                            <div class="qtyBtn d-flex align-items-center">
                                                <div class="qtyDec"><i class="fas fa-minus"></i></div>
                                                <input type="text" name="child_number" id="child_number" readonly="" maxlength="2" value="0">
                                                <div class="qtyInc"><i class="fas fa-plus"></i></div>
                                            </div>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="row mb-2">
                <div class="col-12 col-lg-12 col-xl-12 col-md-12 col-sm-12 col-xs-12">
                    <button type="submit" class="btn btn-danger w-100" name="availability_check" id="availability_check">Check Availability</button>
                </div>
            </div>
        </form>
        <!-- <div class="btn-box pt-2">
            <a href="room-search-result.html" class="theme-btn">Search Now</a>
        </div> -->
    </div>
</div>