#Requires -Version 7.2

<#
.SYNOPSIS
    Exports the declarative version profile catalog for the documentation site.
.PARAMETER ProfilesPath
    Path to setup/common/version-profiles.ps1 in the tooling checkout.
.PARAMETER OutputPath
    File path for the generated compatibility JSON consumed by the site build.
.DESCRIPTION
    Uses the shipped profile catalog as the single source of truth for capability
    availability. The exported JSON is generated during the docs build; it is not
    committed.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$ProfilesPath,
    [Parameter(Mandatory)][string]$OutputPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $ProfilesPath -PathType Leaf)) {
    throw "Version profiles source not found: $ProfilesPath"
}

. $ProfilesPath

$catalog = Get-AlmVersionProfileCatalog
$profiles = [System.Collections.Generic.List[object]]::new()
foreach ($profileId in @($catalog.Keys)) {
    $entry = $catalog[$profileId]
    $supportedProfile = @{
        Supported = $true
        ProfileId = [string]$profileId
        Label = [string]$entry.Label
        Capabilities = @($entry.Capabilities)
    }
    $unsupported = @(Get-AlmVersionProfileUnsupportedFeatures -VersionProfile $supportedProfile)
    # Newer catalogs state the first release that each profile covers. Older ones
    # described only the profile's own release.
    $firstLabel = if ($entry.ContainsKey('FirstVersion')) { "v$($entry.FirstVersion)" } else { [string]$entry.Label }
    $versionProfile = [ordered]@{
        id = [string]$profileId
        firstLabel = $firstLabel
        hasFirstVersion = $entry.ContainsKey('FirstVersion')
        label = [string]$entry.Label
        releaseVersion = [string]$entry.ReleaseVersion
        templateVersion = [string]$entry.TemplateVersion
        floating = [bool]$entry.Floating
        aliases = if ($entry.ContainsKey('Aliases')) { @($entry.Aliases | ForEach-Object { [string]$_ }) } else { @() }
        capabilities = @($entry.Capabilities | ForEach-Object { [string]$_ })
        unsupportedFeatures = @($unsupported | ForEach-Object { [string]$_ })
    }
    $profiles.Add([pscustomobject]$versionProfile)
}

$pinnedProfiles = @($profiles | Where-Object { -not $_.floating } | Sort-Object { [version]$_.releaseVersion })
$orderedProfiles = [System.Collections.Generic.List[object]]::new()
foreach ($versionProfile in $pinnedProfiles) { $orderedProfiles.Add($versionProfile) }
foreach ($versionProfile in @($profiles | Where-Object { $_.floating })) { $orderedProfiles.Add($versionProfile) }

$capabilityIds = [System.Collections.Generic.List[string]]::new()
foreach ($versionProfile in $profiles) {
    foreach ($capability in $versionProfile.capabilities) {
        if (-not $capabilityIds.Contains($capability)) {
            $capabilityIds.Add($capability)
        }
    }
}

$capabilities = foreach ($capabilityId in $capabilityIds) {
    $supporting = @($profiles | Where-Object { $_.capabilities -contains $capabilityId } | ForEach-Object { $_.id })
    # A floating profile has a first fixed release only when the catalog states one.
    $firstSupporting = @($orderedProfiles | Where-Object {
            $_.capabilities -contains $capabilityId -and (-not $_.floating -or $_.hasFirstVersion)
        } | ForEach-Object { $_.firstLabel })

    # Capabilities are introduced additively, so each one is normally a single
    # contiguous range from its first supporting profile to the latest profile.
    # Collect contiguous runs anyway so a future profile can retire a feature
    # without the published range silently claiming it is still available.
    $ranges = [System.Collections.Generic.List[object]]::new()
    $activeFrom = $null
    $activeTo = $null
    $activeReachesCurrent = $false
    foreach ($versionProfile in $orderedProfiles) {
        $supports = $versionProfile.capabilities -contains $capabilityId
        if ($supports) {
            if ($null -eq $activeFrom) {
                $activeFrom = [string]$versionProfile.firstLabel
                $activeReachesCurrent = $false
            }
            $activeTo = [string]$versionProfile.label
            if ($versionProfile.floating) { $activeReachesCurrent = $true }
            continue
        }
        if ($null -ne $activeFrom) {
            $label = if ($activeReachesCurrent) {
                "$activeFrom+"
            }
            elseif ($activeFrom -eq $activeTo) {
                $activeFrom
            }
            else {
                "$activeFrom - $activeTo"
            }
            $ranges.Add([pscustomobject][ordered]@{
                    from = $activeFrom
                    to = if ($activeReachesCurrent) { $null } else { $activeTo }
                    label = $label
                })
            $activeFrom = $null
            $activeTo = $null
            $activeReachesCurrent = $false
        }
    }
    if ($null -ne $activeFrom) {
        $label = if ($activeReachesCurrent) {
            "$activeFrom+"
        }
        elseif ($activeFrom -eq $activeTo) {
            $activeFrom
        }
        else {
            "$activeFrom - $activeTo"
        }
        $ranges.Add([pscustomobject][ordered]@{
                from = $activeFrom
                to = if ($activeReachesCurrent) { $null } else { $activeTo }
                label = $label
            })
    }

    [pscustomobject][ordered]@{
        id = $capabilityId
        label = Get-AlmVersionProfileFeatureLabel -Capability $capabilityId
        firstSupported = if ($firstSupporting.Count -gt 0) { [string]$firstSupporting[0] } else { $null }
        supportedBy = @($supporting)
        ranges = @($ranges)
        core = (@($pinnedProfiles | Where-Object { $_.capabilities -notcontains $capabilityId }).Count -eq 0)
    }
}

$output = [ordered]@{
    source = 'setup/common/version-profiles.ps1'
    profiles = @($profiles)
    capabilities = @($capabilities)
}

$outputDirectory = Split-Path $OutputPath -Parent
if ($outputDirectory -and -not (Test-Path -LiteralPath $outputDirectory -PathType Container)) {
    New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null
}
$output | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $OutputPath -Encoding utf8
Write-Output "Exported $($profiles.Count) version profiles and $($capabilities.Count) capabilities to $OutputPath."
