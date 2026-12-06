+++
title = "SendCrownCrateOpenRequest"
api_version = "101051"
category = "General"
+++

# SendCrownCrateOpenRequest

Sends a request to open a specific Crown Crate.

## Signature

```lua
SendCrownCrateOpenRequest(*integer* _crateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate to open. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local crownCrateId = 12345
if CheckInventorySpaceSilently(GetInventorySpaceRequiredToOpenCrownCrate(crownCrateId)) then
    SendCrownCrateOpenRequest(crownCrateId)
end
