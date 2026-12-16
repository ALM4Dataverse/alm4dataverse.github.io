# Version support

Each row shows which ALM4Dataverse versions support a feature. Choose **Version**
in the header to see what is available in the selected version. The same rules are used by
guided setup and the `alm4d` CLI.

<div class="alm-compat-note" id="alm-profile-note">Showing all versions.</div>

{{COMPATIBILITY_CONTENT}}

## Moving to a newer version

- Review [upgrade notes](usage/upgrade-notes.md) for breaking changes that need action.
- Follow [update an application](usage/updating.md#update-an-application) before rolling a change out.
- Use `alm4d version status --local <path>` to inspect the version configured in a repository.
