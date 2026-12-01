"use strict";
const confirmationDialog = document.querySelector("#confirmation");
const confirmDeleteButton = document.querySelector("#confirm-delete");
const dialogPreview = document.querySelector("#preview-rubrique");
if (confirmationDialog && confirmDeleteButton && dialogPreview) {
  let formToSubmit = null;
  document.querySelectorAll("#content-delete-form").forEach((form) => {
    form.addEventListener("click", (event) => {
      event.stopPropagation();
    });
    form.addEventListener("keydown", (event) => {
      event.stopPropagation();
    });
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const item = form.closest(".content-item");
      const itemPreview = item?.querySelector(".previewrubrique[hidden]");
      if (itemPreview) {
        dialogPreview.replaceChildren(
          ...Array.from(itemPreview.childNodes, (node) => node.cloneNode(true)),
        );
      } else {
        dialogPreview.replaceChildren();
      }
      formToSubmit = form;
      confirmationDialog.showModal();
    });
  });
  confirmDeleteButton.addEventListener("click", () => {
    if (!formToSubmit) {
      return;
    }
    const form = formToSubmit;
    formToSubmit = null;
    confirmationDialog.close();
    form.submit();
  });
  confirmationDialog.addEventListener("close", () => {
    formToSubmit = null;
  });
}
