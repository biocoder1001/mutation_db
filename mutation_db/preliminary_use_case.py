import lamindb as ln

##Querying different collections built from different types of annotations
collections = ln.Collection.filter()
for c in collections:
    print(f" {c.key}  | Description: {c.description}")
    ## mutation_db/curated_mutations  | Description: None
    ## go_terms_mutation_db  | Description: None
    ## snp_db  | Description: None

##Accessing the mutations of only the snp type from all the artifacts in the collection
snp_collection = ln.Collection.get(key="snp_db")
print(f"\nAccessing SNP Collection: {snp_collection.key}")
print(f"Artifacts: {snp_collection.artifacts.count()}")
print('='*80)

##Inspecting the data from particular collection depending on the use case
snp_artifacts = snp_collection.artifacts.all()
df_snp = snp_artifacts[0].load()


