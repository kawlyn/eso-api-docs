+++
title = "GetMinMaxRamEscorts"
api_version = "101051"
category = "General"
+++

# GetMinMaxRamEscorts

Returns the minimum and maximum number of escorts required or possible.

## Signature

```lua
GetMinMaxRamEscorts()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minEscorts | integer | The minimum number of escorts. |
| maxEscorts | integer | The maximum number of escorts. |

## Example

```lua
local minRequiredEscorts, maxPossibleEscorts = GetMinMaxRamEscorts()
local spotFilledTexture = (numEscorts >= minRequiredEscorts) and MIN_MET_TEXTURE or MIN_NOT_MET_TEXTURE
