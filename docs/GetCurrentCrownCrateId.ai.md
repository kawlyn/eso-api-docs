+++
title = "GetCurrentCrownCrateId"
api_version = "101051"
category = "General"
+++

# GetCurrentCrownCrateId

Returns the ID of the currently active Crown Crate.

## Signature

```lua
GetCurrentCrownCrateId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the currently active Crown Crate. |

## Example

```lua
local currentCrateId = GetCurrentCrownCrateId()
local currentCrateName = GetCrownCrateName(currentCrateId)
