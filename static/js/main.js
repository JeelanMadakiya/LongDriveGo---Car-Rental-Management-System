/**
 * LongDriveGo — Base Interactive UI Behaviors
 * Handles mobile navigation drawer, booking search date validation,
 * loading state presentation, and dismissible alerts.
 */
(function () {
  "use strict";

  function initMobileNav() {
    const toggleBtn = document.getElementById("mobile-menu-toggle");
    const mobileMenu = document.getElementById("mobile-menu");
    const iconOpen = document.getElementById("mobile-menu-icon-open");
    const iconClose = document.getElementById("mobile-menu-icon-close");

    if (!toggleBtn || !mobileMenu) return;

    toggleBtn.addEventListener("click", function () {
      const isExpanded = toggleBtn.getAttribute("aria-expanded") === "true";
      toggleBtn.setAttribute("aria-expanded", String(!isExpanded));
      mobileMenu.classList.toggle("hidden", isExpanded);
      if (iconOpen && iconClose) {
        iconOpen.classList.toggle("hidden", !isExpanded);
        iconClose.classList.toggle("hidden", isExpanded);
      }
    });
  }

  function formatDateInput(date) {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, "0");
    const day = String(date.getDate()).padStart(2, "0");
    return `${year}-${month}-${day}`;
  }

  function initSearchForm() {
    const form = document.getElementById("hero-search-form");
    if (!form) return;

    const pickupInput = form.querySelector('input[name="pickup_date"]');
    const returnInput = form.querySelector('input[name="return_date"]');
    const feedbackEl = document.getElementById("search-form-feedback");
    const submitBtn = form.querySelector('button[type="submit"]');
    const btnLabel = submitBtn ? submitBtn.querySelector("[data-btn-label]") : null;
    const btnSpinner = submitBtn ? submitBtn.querySelector("[data-btn-spinner]") : null;

    const today = new Date();
    const tomorrow = new Date(today);
    tomorrow.setDate(today.getDate() + 1);
    const plusFour = new Date(today);
    plusFour.setDate(today.getDate() + 4);

    if (pickupInput && !pickupInput.value) {
      pickupInput.min = formatDateInput(today);
      pickupInput.value = formatDateInput(tomorrow);
    }
    if (returnInput && !returnInput.value) {
      returnInput.min = formatDateInput(tomorrow);
      returnInput.value = formatDateInput(plusFour);
    }

    if (pickupInput && returnInput) {
      pickupInput.addEventListener("change", function () {
        if (pickupInput.value) {
          returnInput.min = pickupInput.value;
          if (returnInput.value && returnInput.value <= pickupInput.value) {
            const nextDay = new Date(pickupInput.value + "T00:00:00");
            nextDay.setDate(nextDay.getDate() + 1);
            returnInput.value = formatDateInput(nextDay);
          }
        }
      });
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      const pickupHub = form.querySelector('select[name="pickup_hub"]')?.value || "";
      const dropoffHub = form.querySelector('select[name="dropoff_hub"]')?.value || "";
      const pickupDate = pickupInput?.value || "";
      const returnDate = returnInput?.value || "";

      if (feedbackEl) {
        feedbackEl.classList.remove("hidden");
      }

      if (!pickupDate || !returnDate || returnDate <= pickupDate) {
        if (feedbackEl) {
          feedbackEl.setAttribute("data-state", "error");
          feedbackEl.className =
            "mt-4 rounded-md border border-brand-rust/30 bg-brand-rust/5 px-4 py-3 text-sm text-brand-rust";
          feedbackEl.textContent = "Please select a return date that is later than your pickup date.";
        }
        return;
      }

      if (submitBtn && btnLabel && btnSpinner) {
        submitBtn.disabled = true;
        btnLabel.textContent = "Preparing Search...";
        btnSpinner.classList.remove("hidden");
      }

      window.setTimeout(function () {
        if (submitBtn && btnLabel && btnSpinner) {
          submitBtn.disabled = false;
          btnLabel.textContent = "Search Fleet";
          btnSpinner.classList.add("hidden");
        }
        if (feedbackEl) {
          feedbackEl.setAttribute("data-state", "info");
          feedbackEl.className =
            "mt-4 rounded-md border border-brand-primary/25 bg-brand-primary/5 px-4 py-3 text-sm text-brand-primary";
          feedbackEl.textContent =
            `Preview search captured: ${pickupHub} to ${dropoffHub} (${pickupDate} to ${returnDate}). ` +
            "Live inventory search will connect to the PostgreSQL fleet catalog in the next milestone.";
        }
      }, 280);
    });
  }

  function initDismissibleAlerts() {
    document.querySelectorAll("[data-dismiss-alert]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        const alertBox = btn.closest("[role='alert']");
        if (alertBox) {
          alertBox.remove();
        }
      });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initMobileNav();
    initSearchForm();
    initDismissibleAlerts();
  });
})();
