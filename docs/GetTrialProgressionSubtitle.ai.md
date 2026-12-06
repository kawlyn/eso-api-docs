+++
title = "GetTrialProgressionSubtitle"
api_version = "101051"
category = "General"
+++

# GetTrialProgressionSubtitle

Returns the subtitle text for the trial progression header.

## Signature

```lua
GetTrialProgressionSubtitle()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| subtitle | string | The subtitle text for the trial progression header. |

## Example

```lua
local subtitle = GetTrialProgressionSubtitle()
self.subtitle:SetText(subtitle)
