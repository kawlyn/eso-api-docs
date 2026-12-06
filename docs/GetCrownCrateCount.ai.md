+++
title = "GetCrownCrateCount"
api_version = "101051"
category = "General"
+++

# GetCrownCrateCount

Returns the number of remaining Crown Crates for the specified crate ID.

## Signature

```lua
GetCrownCrateCount(*integer* _crateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of remaining crates. |

## Example

```lua
local crateCount = GetCrownCrateCount(12345)
if crateCount > 0 then
    print("Remaining crates: " .. crateCount)
end
