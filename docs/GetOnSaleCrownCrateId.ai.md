+++
title = "GetOnSaleCrownCrateId"
api_version = "101051"
category = "General"
+++

# GetOnSaleCrownCrateId

Returns the ID of the Crown Crate currently on sale, or nil if no Crown Crate is on sale.

## Signature

```lua
GetOnSaleCrownCrateId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer:nilable | The ID of the Crown Crate currently on sale, or nil if none are on sale. |

## Example

```lua
local visualCrateId = GetOnSaleCrownCrateId()
