+++
title = "GetEndlessDungeonBuffSelectorBucketTypeChoice"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonBuffSelectorBucketTypeChoice

Returns the ability ID associated with a specific endless dungeon buff bucket type.

## Signature

```lua
GetEndlessDungeonBuffSelectorBucketTypeChoice(*[EndlessDungeonBuffBucketType|#EndlessDungeonBuffBucketType]* _bucketType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bucketType | [EndlessDungeonBuffBucketType|#EndlessDungeonBuffBucketType] | The bucket type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID associated with the bucket type, or 0 if no ability is found. |

## Example

```lua
for bucketType = ENDLESS_DUNGEON_BUFF_BUCKET_TYPE_ITERATION_BEGIN, ENDLESS_DUNGEON_BUFF_BUCKET_TYPE_ITERATION_END do
    local abilityId = GetEndlessDungeonBuffSelectorBucketTypeChoice(bucketType)
    if abilityId > 0 then
        -- Process valid ability
    end
end
