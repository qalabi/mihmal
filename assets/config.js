/* Mihmal store settings — the only file to edit when the live PayPal account is ready. */
window.MIHMAL_CONFIG = {
  /* Put the live PayPal REST app Client ID here. "sb" is the public PayPal sandbox
     client id: buttons render and the sandbox checkout opens, no live money moves. */
  paypalClientId: "sb",

  /* Currency sent to PayPal. Store prices are USD; the on-site currency switch is display only. */
  paypalCurrency: "USD",

  /* Store mailbox that should receive a copy of every order (created with the store domain).
     Leave empty until the store mailbox exists; the confirmation page still shows the reference. */
  storeEmail: "",

  /* Optional POST endpoint that receives the order record as JSON (Worker or similar).
     Leave empty when using Web3Forms below. */
  orderWebhookUrl: "",

  /* Web3Forms access key for the store inbox (dxm9611@gmail.com). When set, every
     completed order is emailed to the store inbox. Get the key from web3forms.com. */
  web3formsAccessKey: "6182b3bb-33e7-4912-900d-a84c6f36bd73",

  /* Shown on the checkout page above the buttons. */
  mode: "sandbox"
};
