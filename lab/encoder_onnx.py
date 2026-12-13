"""Encoder local. Només model i tokenizer aprovats pel laboratori, sense descàrrega."""
from pathlib import Path
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer
from sobirania.semantic import DIM

class Encoder:
    def __init__(self,directori):
        p=Path(directori)
        self.tokenizer=Tokenizer.from_file(str(p/"tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=512)
        self.tokenizer.enable_padding()
        opts=ort.SessionOptions()
        opts.intra_op_num_threads=2
        opts.inter_op_num_threads=1
        self.session=ort.InferenceSession(str(p/"model.onnx"),sess_options=opts,providers=["CPUExecutionProvider"])
        self.inputs={i.name:i for i in self.session.get_inputs()}
        if not {"input_ids","attention_mask"}<=set(self.inputs)<={"input_ids","attention_mask","token_type_ids"}:
            raise ValueError("Contracte ONNX inesperat.")
        if any(i.type!="tensor(int64)" for i in self.inputs.values()):
            raise ValueError("Tipus d'entrada ONNX inesperat.")
        self.output=next((x.name for x in self.session.get_outputs() if x.name=="last_hidden_state"),None)
        if self.output is None:raise ValueError("Sortida ONNX inesperada.")
    def __call__(self,texts):
        if not 1<=len(texts)<=32:raise ValueError("Lot no admès.")
        es=self.tokenizer.encode_batch(texts)
        ids=np.asarray([x.ids for x in es],dtype=np.int64)
        mask=np.asarray([x.attention_mask for x in es],dtype=np.int64)
        types=np.asarray([x.type_ids for x in es],dtype=np.int64)
        tots={"input_ids":ids,"attention_mask":mask,"token_type_ids":types}
        hidden=self.session.run([self.output],{k:tots[k] for k in self.inputs})[0]
        if hidden.shape!=(*ids.shape,DIM):raise ValueError("Dimensions inesperades.")
        # Mean pooling amb màscara, d'acord amb la documentació E5.
        weights=mask[:,:,None]
        pooled=(hidden*weights).sum(axis=1)/weights.sum(axis=1)
        if not np.isfinite(pooled).all():raise ValueError("Embedding no finit.")
        return pooled.tolist()
