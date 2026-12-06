+++
title = "GetNextOwnedCrownCrateId"
api_version = "101051"
category = "General"
+++

# GetNextOwnedCrownCrateId

Returns the ID of the next owned Crown Crate after the specified ID.

## Signature

```lua
GetNextOwnedCrownCrateId(lastCrateId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastCrateId | integer:nilable | The ID of the last Crown Crate checked, or nil to start from the beginning. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextCrateId | integer:nilable | The ID of the next owned Crown Crate, or nil if no more crates exist. |

## Example

```lua
local nextCrateId = GetNextOwnedCrownCrateId(lastCrateId)
