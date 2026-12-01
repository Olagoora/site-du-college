const confirmationDialog =
  document.querySelector<HTMLDialogElement>("#confirmation");
const confirmDeleteButton =
  document.querySelector<HTMLButtonElement>("#confirm-delete");
const dialogPreview =
  document.querySelector<HTMLDivElement>("#preview-rubrique");

if (confirmationDialog && confirmDeleteButton && dialogPreview) {
  let formToSubmit: HTMLFormElement | null = null;

  document
    .querySelectorAll<HTMLFormElement>("#content-delete-form")
    .forEach((form) => {
      form.addEventListener("click", (event) => {
        event.stopPropagation();
      });

      form.addEventListener("keydown", (event) => {
        event.stopPropagation();
      });

      form.addEventListener("submit", (event) => {
        event.preventDefault();

        const item = form.closest<HTMLElement>(".content-item");
        const itemPreview = item?.querySelector<HTMLDivElement>(
          ".previewrubrique[hidden]",
        );

        if (itemPreview) {
          dialogPreview.replaceChildren(
            ...Array.from(itemPreview.childNodes, (node) =>
              node.cloneNode(true),
            ),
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
