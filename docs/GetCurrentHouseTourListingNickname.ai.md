+++
title = "GetCurrentHouseTourListingNickname"
api_version = "101051"
category = "General"
+++

# GetCurrentHouseTourListingNickname

Retrieves the custom nickname assigned by the owner to a house currently listed in House Tours.

## Signature

```lua
GetCurrentHouseTourListingNickname()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nickname | string | The custom nickname assigned by the owner, or an empty string if no custom nickname has been set. |

## Example

```lua
local nickname = GetCurrentHouseTourListingNickname()
