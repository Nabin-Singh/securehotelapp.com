// Date Picker Js
$(function() {
    var defaultdate = new Date();
    $("#from").datepicker({
        changeMonth: false,
        numberOfMonths: 2,
        onClose: function(selectedDate) {
            cSelDate = $("#from").datepicker('getDate');
            if (cSelDate) {
                cSelDate.setDate(cSelDate.getDate() + 1);
                $("#to").datepicker("option", "minDate", cSelDate);
                $("#to").focus();
            }
        },
        dateFormat: 'yy-mm-dd',
        minDate: new Date(),
    });
    $("#to").datepicker({
        changeMonth: false,
        numberOfMonths: 2,
        dateFormat: 'yy-mm-dd',
        maxDate: '+2Y',
        minDate: new Date(),
    });
    var todaysDate = new Date();
    $("#from").datepicker("setDate", todaysDate);
    var tomorrow = new Date();
    tomorrow.setDate(todaysDate.getDate() + 1);
    $("#to").datepicker("setDate", tomorrow);
});




// Dropdown toggel quntity selection js

function numberButtonFunc(t) {
    var n, a = t.parent().find("input").val();
    $('input[type="text"]').each(function() {
        parseInt($(this).val())
    }),
    n = t.hasClass("qtyInc") ? parseFloat(a) + 1 : a > 0 ? parseFloat(a) - 1 : 0, t.parent().find("input").val(n).trigger("change")
}

$(document).on("click", ".qtyDec, .qtyInc", function() {
    numberButtonFunc($(this))
}),
$(".gty-container").each(function() {
    var t = $(this);
    $('input[name="adult_number"]', t).change(function() {
        var n = parseInt($(this).val()),
            a = n;
        "number" == typeof n && (a = n < 2 ? n + " " + $(".adult", t).data("text") : n + " " + $(".adult", t).data("text-multi")), $(".adult", t).html(a)
    }), $('input[name="adult_number"]', t).trigger("change"), $('input[name="child_number"]', t).change(function() {
        var n = parseInt($(this).val()),
            a = n;
        "number" == typeof n && (a = n < 2 ? n + " " + $(".children", t).data("text") : n + " " + $(".children", t).data("text-multi")), $(".children", t).html(a)
    }), $('input[name="child_number"]', t).trigger("change"), $('input[name="infant_number"]', t).change(function() {
        var n = parseInt($(this).val()),
            a = n;
        "number" == typeof n && (a = n < 2 ? n + " " + $(".infant", t).data("text") : n + " " + $(".infant", t).data("text-multi")), $(".infant", t).html(a)
    }), $('input[name="infant_number"]', t).trigger("change")

    $('input[name="no_of_nights"]', t).change(function() {
        var n = parseInt($(this).val()),
            a = n;
        "number" == typeof n && (a = n < 2 ? n + " " + $(".nights", t).data("text") : n + " " + $(".nights", t).data("text-multi")), $(".nights", t).html(a)
    }), $('input[name="no_of_nights"]', t).trigger("change")

    $('input[name="no_of_rooms"]', t).change(function() {
        var n = parseInt($(this).val()),
            a = n;
        "number" == typeof n && (a = n < 2 ? n + " " + $(".room", t).data("text") : n + " " + $(".room", t).data("text-multi")), $(".room", t).html(a)
    }), $('input[name="no_of_rooms"]', t).trigger("change")
});



! function(e) {
    "use strict";
    var t = e(window);
    t.on("load", function() {
        var l = e(document),
            i = e(".main-menu-content .dropdown-menu-item");


        l.on("click", ".multi-flight-remove", function() {
            e(".multi-flight-remove").closest(".multi-flight-wrap").find(".multi-flight-field").not(":first").last().remove()
        }), l.on("click", ".toggle-menu > li .toggle-menu-icon", function(t) {
            return t.preventDefault(), e(this).closest("li").siblings().removeClass("active").find(".toggle-drop-menu, .dropdown-menu-item").slideUp(200), e(this).closest("li").toggleClass("active").find(".toggle-drop-menu, .dropdown-menu-item").slideToggle(200), !1
        }), e(".dropdown-btn").on("click", function(t) {
            t.preventDefault(), e(this).next(".dropdown-menu-wrap").slideToggle(300), t.stopPropagation()
        }), l.on("click", function(t) {
            var l = e(".dropdown-contain");
            l === t.target || l.has(t.target).length || e(".dropdown-menu-wrap").slideUp(300)
        })

    })
}(jQuery);