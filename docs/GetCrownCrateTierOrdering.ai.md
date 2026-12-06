+++
title = "GetCrownCrateTierOrdering"
api_version = "101051"
category = "General"
+++

# GetCrownCrateTierOrdering

Returns the ordering value for a specific Crown Crate tier.

## Signature

```lua
GetCrownCrateTierOrdering(*integer* _tierId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tierId | integer | The ID of the Crown Crate tier. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tierOrdering | integer | The ordering value for the specified tier. |

## Example

```lua
local tierOrdering = GetCrownCrateTierOrdering(tierId)
