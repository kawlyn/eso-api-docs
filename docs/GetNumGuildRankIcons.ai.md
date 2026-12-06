+++
title = "GetNumGuildRankIcons"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildRankIcons

Returns the total number of rank icons available for a guild.

## Signature

```lua
GetNumGuildRankIcons()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGuildRankIcons | integer | The total number of rank icons available for a guild. |

## Example

```lua
for i = 1, GetNumGuildRankIcons() do
    local data = CreateRankIconPickerDataObject(i)
    rankIconPickerGridList:AddEntry(data, templateData.entryTemplate)
end
