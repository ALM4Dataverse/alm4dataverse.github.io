/* ALM4Dataverse docs behavior: version/profile selectors and compatibility badges. */
(function () {
  'use strict';

  var storageKey = 'alm4d-docs-profile';
  var scriptUrl = document.currentScript && document.currentScript.src
    ? document.currentScript.src
    : window.location.href;
  var compatibilityUrl = new URL('../compatibility.json', scriptUrl).href;

  function bindNavigationSelects(selector) {
    document.querySelectorAll(selector).forEach(function (select) {
      select.addEventListener('change', function () {
        if (select.value) {
          window.location.href = select.value;
        }
      });
    });
  }

  function initVersionSelector() {
    bindNavigationSelects('#alm-version-select, #alm-version-select-mobile');
  }

  function initProjectSelector() {
    bindNavigationSelects('#alm-project-select, #alm-project-select-mobile');
  }

  var versionPromptStorageKey = 'alm4d-version-prompt-dismissed';
  var pinnedVersionPath = /(?:^|\/)v\d+\.\d+\.\d+(?:\.\d+)?(?:\/|$)/;

  function getExternalReferrer() {
    if (!document.referrer) {
      return null;
    }
    try {
      var referrer = new URL(document.referrer);
      if (referrer.origin === window.location.origin) {
        return null;
      }
      return referrer.protocol === 'http:' || referrer.protocol === 'https:' ? referrer : null;
    } catch (error) {
      return null;
    }
  }

  function currentProjectId() {
    var projectMeta = document.querySelector('meta[name="alm-project"]');
    return projectMeta ? (projectMeta.getAttribute('content') || '') : '';
  }

  function versionPromptStorageName() {
    return versionPromptStorageKey + ':' + currentProjectId();
  }

  function wasVersionPromptDismissed() {
    try {
      return window.sessionStorage.getItem(versionPromptStorageName()) === '1';
    } catch (error) {
      return false;
    }
  }

  function markVersionPromptDismissed() {
    try {
      window.sessionStorage.setItem(versionPromptStorageName(), '1');
    } catch (error) {
      /* Storage can be unavailable in restricted browser contexts. */
    }
  }

  function getVersionPromptOptions() {
    var selects = Array.from(document.querySelectorAll('#alm-version-select, #alm-version-select-mobile'));
    var source = selects.find(function (select) {
      return select.options.length > 1;
    });
    if (!source) {
      return null;
    }
    var options = Array.from(source.options)
      .map(function (option) {
        return { value: option.value, title: option.textContent.trim() };
      })
      .filter(function (option) {
        return option.value;
      });
    return options.length > 1 ? { currentValue: source.value, options: options } : null;
  }

  function appendVersionPromptText(parent, tagName, className, text) {
    var element = document.createElement(tagName);
    element.className = className;
    element.textContent = text;
    parent.appendChild(element);
    return element;
  }

  function initVersionPrompt() {
    if (currentProjectId() === 'enterprise-alm-for-power-platform' ||
        pinnedVersionPath.test(window.location.pathname) ||
        wasVersionPromptDismissed()) {
      return;
    }
    var referrer = getExternalReferrer();
    var versionData = getVersionPromptOptions();
    if (!referrer || !versionData || typeof window.HTMLDialogElement === 'undefined') {
      return;
    }

    var dialog = document.createElement('dialog');
    dialog.className = 'alm-version-prompt';
    dialog.setAttribute('aria-labelledby', 'alm-version-prompt-title');
    dialog.setAttribute('aria-describedby', 'alm-version-prompt-description');

    var panel = document.createElement('div');
    panel.className = 'alm-version-prompt__panel';
    dialog.appendChild(panel);

    var closeButton = document.createElement('button');
    closeButton.type = 'button';
    closeButton.className = 'alm-version-prompt__close';
    closeButton.setAttribute('aria-label', 'Close version chooser');
    closeButton.textContent = '\u00d7';
    closeButton.addEventListener('click', function () {
      dialog.close();
    });
    panel.appendChild(closeButton);

    appendVersionPromptText(panel, 'p', 'alm-version-prompt__eyebrow', 'Documentation version');
    var title = appendVersionPromptText(panel, 'h2', 'alm-version-prompt__title', 'Choose the version you need');
    title.id = 'alm-version-prompt-title';
    var description = document.createElement('p');
    description.id = 'alm-version-prompt-description';
    description.className = 'alm-version-prompt__description';
    description.appendChild(document.createTextNode('You arrived from '));
    var referrerName = document.createElement('strong');
    referrerName.textContent = referrer.host || referrer.origin;
    description.appendChild(referrerName);
    description.appendChild(document.createTextNode(
      '. Documentation changes between releases; pick the version that matches what you use. You can change this later with the Docs version selector.'
    ));
    panel.appendChild(description);

    var optionsList = document.createElement('ul');
    optionsList.className = 'alm-version-prompt__options';
    var stableOption = versionData.options.find(function (option) {
      return /(?:^|\/)stable\/?$/.test(option.value);
    });
    var selectedValue = stableOption ? stableOption.value : versionData.currentValue;
    var selectedLink = null;
    versionData.options.forEach(function (option) {
      var item = document.createElement('li');
      var link = document.createElement('a');
      var isSelected = option.value === selectedValue;
      var isCurrent = option.value === versionData.currentValue;
      link.className = 'alm-version-prompt__option' + (isSelected ? ' alm-version-prompt__option--selected' : '');
      link.href = option.value;
      link.textContent = option.title;
      if (isSelected) {
        link.setAttribute('aria-current', 'true');
        selectedLink = link;
      }
      link.addEventListener('click', function (event) {
        markVersionPromptDismissed();
        if (isCurrent) {
          event.preventDefault();
          dialog.close();
        }
      });
      item.appendChild(link);
      optionsList.appendChild(item);
    });
    panel.appendChild(optionsList);

    var actions = document.createElement('div');
    actions.className = 'alm-version-prompt__actions';
    var keepButton = document.createElement('button');
    keepButton.type = 'button';
    keepButton.className = 'alm-version-prompt__dismiss';
    keepButton.textContent = 'Continue with this version';
    keepButton.addEventListener('click', function () {
      dialog.close();
    });
    actions.appendChild(keepButton);
    panel.appendChild(actions);

    dialog.addEventListener('close', markVersionPromptDismissed);
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog) {
        dialog.close();
      }
    });

    document.body.appendChild(dialog);
    try {
      dialog.showModal();
      if (selectedLink) {
        selectedLink.focus();
      }
    } catch (error) {
      dialog.remove();
    }
  }

  function getProfile(compatibility, profileId) {
    if (!compatibility || !Array.isArray(compatibility.profiles)) {
      return null;
    }
    return compatibility.profiles.find(function (profile) {
      return profile.id === profileId;
    }) || null;
  }

  function capabilityLabel(compatibility, capabilityId) {
    var capability = (compatibility.capabilities || []).find(function (item) {
      return item.id === capabilityId;
    });
    return capability ? capability.label : capabilityId;
  }

  function joinLabels(labels) {
    if (labels.length === 0) {
      return '';
    }
    if (labels.length === 1) {
      return labels[0];
    }
    if (labels.length === 2) {
      return labels[0] + ' and ' + labels[1];
    }
    return labels.slice(0, -1).join(', ') + ' and ' + labels[labels.length - 1];
  }

  function applyProfile(compatibility, profileId) {
    var profile = getProfile(compatibility, profileId);
    document.querySelectorAll('#alm-profile-select, #alm-profile-select-mobile').forEach(function (select) {
      if (select.value !== (profileId || '')) {
        select.value = profileId || '';
      }
    });

    var note = document.getElementById('alm-profile-note');
    if (note) {
      note.textContent = profile
        ? 'Showing features for ALM4Dataverse ' + profile.label + '.'
        : 'Showing all versions.';
    }

    document.querySelectorAll('.alm-range-table tr[data-capability]').forEach(function (row) {
      var capabilityId = row.getAttribute('data-capability');
      var status = row.querySelector('.alm-range-status');
      if (!status) {
        return;
      }
      if (!profile || !Array.isArray(profile.capabilities)) {
        status.textContent = '\u2013';
        status.className = 'alm-range-status';
        return;
      }
      var supported = profile.capabilities.indexOf(capabilityId) !== -1;
      var capability = (compatibility.capabilities || []).find(function (item) {
        return item.id === capabilityId;
      });
      if (supported) {
        status.textContent = 'Available';
        status.className = 'alm-range-status alm-range-status--ok';
      } else {
        status.textContent = capability && capability.firstSupported
          ? 'Needs ' + capability.firstSupported + ' or later'
          : 'Not available';
        status.className = 'alm-range-status alm-range-status--blocked';
      }
    });

    document.querySelectorAll('.alm-compat-banner').forEach(function (banner) {
      var capabilities = (banner.getAttribute('data-capabilities') || '')
        .split(',')
        .map(function (item) { return item.trim(); })
        .filter(Boolean);
      var title = banner.querySelector('.alm-compat-banner__title');
      var text = banner.querySelector('.alm-compat-banner__text');
      if (!title || !text) {
        return;
      }
      if (!banner.dataset.defaultTitle) {
        banner.dataset.defaultTitle = title.textContent;
        banner.dataset.defaultText = text.innerHTML;
      }

      banner.classList.remove('alm-compat-banner--ok', 'alm-compat-banner--blocked');

      if (!profile) {
        title.textContent = banner.dataset.defaultTitle;
        text.innerHTML = banner.dataset.defaultText;
        banner.querySelector('.alm-compat-banner__icon').textContent = 'i';
        return;
      }

      if (!compatibility || !Array.isArray(profile.capabilities)) {
        return;
      }

      var unsupported = capabilities.filter(function (capability) {
        return profile.capabilities.indexOf(capability) === -1;
      });
      var labels = joinLabels(capabilities.map(function (capability) {
        return capabilityLabel(compatibility, capability);
      }));

      if (unsupported.length === 0) {
        banner.classList.add('alm-compat-banner--ok');
        title.textContent = 'Available in ALM4Dataverse ' + profile.label;
        text.innerHTML = 'This page covers ' + labels + ', which is available in this version. '
          + '<a href="' + relativeCompatibilityLink(text) + '">See version support</a>.';
        banner.querySelector('.alm-compat-banner__icon').textContent = '\u2713';
        return;
      }

      var firstSupported = null;
      unsupported.forEach(function (capabilityId) {
        var capability = (compatibility.capabilities || []).find(function (item) {
          return item.id === capabilityId;
        });
        if (capability && capability.firstSupported) {
          if (!firstSupported || compareVersions(capability.firstSupported, firstSupported) > 0) {
            firstSupported = capability.firstSupported;
          }
        }
      });
      banner.classList.add('alm-compat-banner--blocked');
      title.textContent = 'Not available in ALM4Dataverse ' + profile.label;
      text.innerHTML = 'Needs ALM4Dataverse ' + (firstSupported || 'a newer version')
        + ' or later. <a href="' + relativeCompatibilityLink(text) + '">See version support</a>.';
      banner.querySelector('.alm-compat-banner__icon').textContent = '!';
    });
  }

  function relativeCompatibilityLink(textElement) {
    var link = textElement.querySelector('a');
    if (link) {
      return link.getAttribute('href');
    }
    return '../compatibility/';
  }

  function compareVersions(a, b) {
    var left = a.replace(/^v/, '').split('.').map(Number);
    var right = b.replace(/^v/, '').split('.').map(Number);
    var length = Math.max(left.length, right.length);
    for (var index = 0; index < length; index += 1) {
      var difference = (left[index] || 0) - (right[index] || 0);
      if (difference !== 0) {
        return difference;
      }
    }
    return 0;
  }

  function initProfileSelector() {
    var selects = Array.from(document.querySelectorAll('#alm-profile-select, #alm-profile-select-mobile'));
    if (selects.length === 0) {
      return;
    }

    var saved = '';
    try {
      saved = window.localStorage.getItem(storageKey) || '';
    } catch (error) {
      saved = '';
    }
    if (saved) {
      selects.forEach(function (select) {
        select.value = saved;
      });
    }

    fetch(compatibilityUrl)
      .then(function (response) {
        if (!response.ok) {
          throw new Error('Could not load compatibility data: ' + response.status);
        }
        return response.json();
      })
      .then(function (compatibility) {
        applyProfile(compatibility, selects[0].value);
        selects.forEach(function (select) {
          select.addEventListener('change', function () {
            var profileId = select.value;
            try {
              if (profileId) {
                window.localStorage.setItem(storageKey, profileId);
              } else {
                window.localStorage.removeItem(storageKey);
              }
            } catch (error) {
              /* Storage can be unavailable in restricted browser contexts. */
            }
            applyProfile(compatibility, profileId);
          });
        });
      })
      .catch(function () {
        /* The static banners remain useful when compatibility data cannot be loaded. */
      });
  }

  function initProjectClass() {
    var projectMeta = document.querySelector('meta[name="alm-project"]');
    if (!projectMeta) {
      return;
    }
    var project = projectMeta.getAttribute('content');
    document.documentElement.classList.add(
      project === 'enterprise-alm-for-power-platform' ? 'alm-site-enterprise-alm' : 'alm-site-utility'
    );
  }

  function initSearchShortcut() {
    var projectMeta = document.querySelector('meta[name="alm-project"]');
    var isEnterpriseAlm = projectMeta && projectMeta.getAttribute('content') === 'enterprise-alm-for-power-platform';
    var form = document.querySelector('.md-search__form');
    if (form && !isEnterpriseAlm && !form.querySelector('.alm-search-hint')) {
      var hint = document.createElement('span');
      hint.className = 'alm-search-hint';
      hint.setAttribute('aria-hidden', 'true');
      hint.textContent = 'Ctrl K';
      form.appendChild(hint);
    }
    var field = document.querySelector('.md-search__input');
    if (field && !isEnterpriseAlm) {
      field.placeholder = 'Search documentation';
      field.setAttribute('aria-label', 'Search documentation');
    }
    document.addEventListener('keydown', function (event) {
      if (!(event.ctrlKey || event.metaKey) || event.altKey || event.key.toLowerCase() !== 'k') {
        return;
      }
      var toggle = document.getElementById('__search');
      var searchInput = document.querySelector('.md-search__input');
      if (!toggle || !searchInput) {
        return;
      }
      event.preventDefault();
      if (!toggle.checked) {
        toggle.click();
      }
      window.setTimeout(function () {
        searchInput.focus();
      }, 0);
    });
  }

  function initMermaid() {
    var diagrams = document.querySelectorAll('.mermaid');
    if (!diagrams.length) {
      return;
    }
    import('https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs')
      .then(function (module) {
        var mermaid = module.default;
        var dark = document.documentElement.getAttribute('data-md-color-scheme') === 'slate'
          || document.body.getAttribute('data-md-color-scheme') === 'slate';
        var projectMeta = document.querySelector('meta[name="alm-project"]');
        var isEnterpriseAlm = projectMeta && projectMeta.getAttribute('content') === 'enterprise-alm-for-power-platform';
        var themeVariables = isEnterpriseAlm
          ? {
              primaryColor: '#e3f2ef',
              primaryTextColor: '#10233f',
              primaryBorderColor: '#0d7668',
              lineColor: '#2d3f56',
              secondaryColor: '#f1f5f4',
              tertiaryColor: '#ffffff'
            }
          : {
              primaryColor: '#ecfdf5',
              primaryTextColor: '#134e4a',
              primaryBorderColor: '#0f766e',
              lineColor: '#0f766e',
              secondaryColor: '#f2f4f7',
              tertiaryColor: '#f9fafb'
            };
        mermaid.initialize({
          startOnLoad: false,
          theme: dark ? 'dark' : 'base',
          themeVariables: themeVariables
        });
        mermaid.run({ nodes: diagrams });
      })
      .catch(function () {
        /* Leave the diagram source readable if the CDN is unavailable. */
      });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () {
      initProjectClass();
      initProjectSelector();
      initVersionSelector();
      initVersionPrompt();
      initProfileSelector();
      initSearchShortcut();
      initMermaid();
    });
  } else {
    initProjectClass();
    initProjectSelector();
    initVersionSelector();
    initVersionPrompt();
    initProfileSelector();
    initSearchShortcut();
    initMermaid();
  }
})();
