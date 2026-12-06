+++
title = "GetCrownCrateName"
api_version = "101051"
category = "General"
+++

# GetCrownCrateName

Returns the display name of a Crown Crate based on its ID.

## Signature

```lua
GetCrownCrateName(*integer* _crateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| crateName | string | The display name of the Crown Crate. |

## Example

```lua
local crateName = GetCrownCrateName(123)
