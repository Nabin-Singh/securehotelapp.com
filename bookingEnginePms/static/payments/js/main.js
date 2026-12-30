fetch("/payment/config/")
.then((result) => { return result.json(); })
.then((data) => {
  // Initialize Stripe.js
  const stripe = Stripe(data.publicKey);

  // new
  // Event handler
  document.querySelector("#submitBtn").addEventListener("click", () => {
      // Get Checkout Session ID
             var email = document.getElementById('guest_email_id').value;
             if (email.length == 0) {
                alert("Please enter your email address.");
                return;
             }
             fetch("/payment/create-checkout-session/",{
                method: 'POST',
                body: JSON.stringify(
                    {
                        name: document.getElementById('guest_first_name').value,
                        lname: document.getElementById('guest_last_name').value,
                        email: email,
                        phone: document.getElementById('guest_phone_number').value,
                        special_requests: document.getElementById('special_requests').value,
                        group_id: document.getElementById('group_id').value,
                        property_id: document.getElementById('property_id').value,
                        check_in_time: document.getElementById('check_in_time').value,
                        check_out_time: document.getElementById('check_out_time').value,
                        booking_table_data: document.getElementById('booking_table_data').value,
                        totalAmount: document.getElementById('totalAmount').value,
                        resortName: document.getElementById('resortName').value,
                    }
                )
             })

            .then((result) => { return result.json(); })
            .then((data) => {
            console.log(data);
            // Redirect to Stripe Checkout
            return stripe.redirectToCheckout({sessionId: data.sessionId})
            })
            .then((res) => {
            console.log(res);
            });
  });
});