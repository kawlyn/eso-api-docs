+++
title = "GetNumTamrielTomeFeaturedRewards"
api_version = "101051"
category = "General"
+++

# GetNumTamrielTomeFeaturedRewards

Returns the number of featured rewards for a specific Tamriel Tome ID.

## Signature

```lua
GetNumTamrielTomeFeaturedRewards(tamrielTomeId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tamrielTomeId | integer | The ID of the Tamriel Tome. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numFeaturedRewards | integer | The number of featured rewards for the specified Tamriel Tome ID. |

## Example

```lua
local numRewards = GetNumTamrielTomeFeaturedRewards(tomeId)
