+++
title = "GetNumTrialProgressionTracks"
api_version = "101051"
category = "General"
+++

# GetNumTrialProgressionTracks

Returns the total number of trial progression tracks available.

## Signature

```lua
GetNumTrialProgressionTracks()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTracks | integer | The number of trial progression tracks. |

## Example

```lua
local numTracks = GetNumTrialProgressionTracks()

if numTracks < 1 then
    return
end
