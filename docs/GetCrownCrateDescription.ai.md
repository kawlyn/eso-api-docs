+++
title = "GetCrownCrateDescription"
api_version = "101051"
category = "General"
+++

# GetCrownCrateDescription

Returns the description text for a specific Crown Crate.

## Signature

```lua
GetCrownCrateDescription(*integer* _crateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| crateDescription | string | The description text of the Crown Crate. |

## Example

```lua
local description = GetCrownCrateDescription(crateId)
print(description)
